"""Rewrite every NetCDF label in a collection, in its own process.

A change that applies to a whole collection touches every label in it, and reading a large file
from a cold disk can take a minute. Too long for one request, so it runs like PDS validate does:
`manage.py refresh_netcdf_labels <id>` in its own session.
"""
import os
import re
import subprocess
import sys

from django.conf import settings
from django.utils import timezone

# How long a worker waits for a label update already running on the bundle.
LOCK_WAIT_SECONDS = 10 * 60

# Everything up to the last slash of a server path, so the page shows only the file name.
_SERVER_PATH = re.compile(r"/(?:[^/\s'\"]+/)+")


def _environment():
    environment = os.environ.copy()
    settings_module = os.environ.get('DJANGO_SETTINGS_MODULE') or settings.SETTINGS_MODULE
    if settings_module:
        # The child must open the same database as the request that queued it.
        environment['DJANGO_SETTINGS_MODULE'] = settings_module
    return environment


def launch(refresh):
    """Start the worker for one row. Returns False if the process couldn't start."""
    command = [sys.executable, os.path.join(settings.BASE_DIR, 'manage.py'),
               'refresh_netcdf_labels', str(int(refresh.pk))]
    try:
        subprocess.Popen(command, cwd=settings.BASE_DIR, env=_environment(),  # nosec B603: fixed argv, no shell
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    except OSError as error:
        print('label refresh {}: could not start: {}'.format(refresh.pk, error))
        return False
    return True


def start(collection):
    """Queue a rewrite of every label in this collection and start a worker for it."""
    from build.models import NetCDFFile, NetCDFLabelRefresh

    refresh = NetCDFLabelRefresh.objects.create(
        bundle=collection.bundle, collection=collection,
        total=NetCDFFile.objects.filter(collection=collection).count())

    # The new row covers everything an older finished one did.
    (NetCDFLabelRefresh.objects.filter(collection=collection, pk__lt=refresh.pk)
     .exclude(status__in=NetCDFLabelRefresh.ACTIVE).delete())

    # Inline runs the same worker in the request. For tests, or a server that can't start processes.
    if getattr(settings, 'NETCDF_LABEL_REFRESH_INLINE', False):
        run(refresh.pk)
        refresh.refresh_from_db()
    elif not launch(refresh):
        _finish(refresh, ['ELSA could not start updating the labels.'])
    return refresh


def _newer_exists(refresh):
    from build.models import NetCDFLabelRefresh
    return NetCDFLabelRefresh.objects.filter(
        collection_id=refresh.collection_id, pk__gt=refresh.pk).exists()


def _finish(refresh, errors):
    from build.models import NetCDFLabelRefresh
    now = timezone.now()
    refresh.status = NetCDFLabelRefresh.FAILED if errors else NetCDFLabelRefresh.DONE
    refresh.errors = '\n'.join(errors)
    refresh.finished_at = now
    refresh.heartbeat_at = now
    refresh.save(update_fields=['status', 'errors', 'finished_at', 'heartbeat_at'])


def run(pk):
    """The worker. Never raises: whatever goes wrong ends up on the row for the owner to see."""
    from build.label_upgrades import UpgradeBusy, _BundleLock
    from build.models import NetCDFFile, NetCDFLabelRefresh
    from build.views import regenerate_netcdf_labels

    now = timezone.now()
    # Claim it, so a second worker for the same row does nothing.
    claimed = NetCDFLabelRefresh.objects.filter(pk=pk, status=NetCDFLabelRefresh.QUEUED).update(
        status=NetCDFLabelRefresh.RUNNING, started_at=now, heartbeat_at=now)
    if not claimed:
        return None
    refresh = NetCDFLabelRefresh.objects.select_related('bundle').get(pk=pk)

    try:
        # Waits for a label upgrade on the same bundle, so the two never write the same files.
        with _BundleLock(refresh.bundle_id, LOCK_WAIT_SECONDS):
            files = list(NetCDFFile.objects.filter(collection_id=refresh.collection_id).order_by('pk'))
            refresh.total = len(files)
            refresh.heartbeat_at = timezone.now()
            refresh.save(update_fields=['total', 'heartbeat_at'])

            errors = []
            for index, netcdf_file in enumerate(files, start=1):
                # A newer save queued its own rewrite, which will cover these files with newer values.
                if _newer_exists(refresh):
                    _finish(refresh, [])
                    return refresh
                errors.extend(regenerate_netcdf_labels(refresh.bundle, [netcdf_file]))
                refresh.done = index
                refresh.heartbeat_at = timezone.now()
                refresh.save(update_fields=['done', 'heartbeat_at'])

            _finish(refresh, errors)
    except UpgradeBusy:
        _finish(refresh, ['ELSA was busy updating other labels in this bundle. Please try again.'])
    except Exception as error:                           # noqa: BLE001 - recorded on the row
        # The details can hold server paths, so they go to the log, not the page.
        print('label refresh {}: {}'.format(pk, error))
        _finish(refresh, ['ELSA hit a problem updating the labels ({}). Please try again, or '
                          'contact the ELSA team if it keeps happening.'.format(type(error).__name__)])
    return refresh


def latest(bundle):
    """The newest row for each collection in this bundle, oldest collection first."""
    from build.models import NetCDFLabelRefresh

    newest = {}
    for refresh in (NetCDFLabelRefresh.objects.filter(bundle=bundle)
                    .select_related('collection').order_by('pk')):
        newest[refresh.collection_id] = refresh
    return [newest[key] for key in sorted(newest)]


def outstanding(bundle):
    """Rows still running or that failed. Done ones are left out."""
    now = timezone.now()
    return [refresh for refresh in latest(bundle) if refresh.state(now) != 'done']


def settled(bundle):
    """True when no rewrite is running or failed. The submission gate reads this."""
    return not outstanding(bundle)


def describe(refresh, now=None):
    """What the page and the status endpoint show for one row."""
    # The row keeps the full text for staff. The owner sees file names, not server paths.
    errors = [_SERVER_PATH.sub('', line) for line in refresh.errors.splitlines() if line.strip()]
    return {
        'id': refresh.pk,
        'collection_id': refresh.collection_id,
        'collection': refresh.collection.collection_name,
        'state': refresh.state(now),
        'done': refresh.done,
        'total': refresh.total,
        'errors': errors[:5],
        'more_errors': max(0, len(errors) - 5),
    }
