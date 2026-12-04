"""Rewrite every NetCDF label in one collection. Started by the AMA editor, see build/label_refresh.py.

    python3 manage.py refresh_netcdf_labels <refresh id>
"""
from django.core.management.base import BaseCommand

from build import label_refresh


class Command(BaseCommand):
    help = 'Rewrite the NetCDF labels for one queued NetCDFLabelRefresh row.'

    def add_arguments(self, parser):
        parser.add_argument('refresh_id', type=int)

    def handle(self, *args, **options):
        refresh = label_refresh.run(options['refresh_id'])
        if refresh is None:
            self.stdout.write('Nothing to do: that row is not queued.')
            return
        self.stdout.write('{}: {} of {} labels, {}.'.format(
            refresh.collection.collection_name, refresh.done, refresh.total, refresh.status))
