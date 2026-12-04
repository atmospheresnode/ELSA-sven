from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


def to_utf8mb4(apps, schema_editor):
    # New tables get latin1 on ELSA's MariaDB, and the errors column can hold any file name.
    db = schema_editor.connection
    if db.vendor != 'mysql':
        return
    with db.cursor() as cursor:
        cursor.execute('ALTER TABLE {0} CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci'.format(
            db.ops.quote_name('build_netcdflabelrefresh')))


class Migration(migrations.Migration):

    dependencies = [
        ('build', '0085_netcdf_local_storage'),
    ]

    operations = [
        migrations.CreateModel(
            name='NetCDFLabelRefresh',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('status', models.CharField(choices=[('queued', 'Queued'), ('running', 'Running'), ('done', 'Done'), ('failed', 'Failed')], default='queued', max_length=10)),
                ('total', models.PositiveIntegerField(default=0)),
                ('done', models.PositiveIntegerField(default=0)),
                ('errors', models.TextField(blank=True, default='')),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('started_at', models.DateTimeField(blank=True, null=True)),
                ('finished_at', models.DateTimeField(blank=True, null=True)),
                ('heartbeat_at', models.DateTimeField(blank=True, null=True)),
                ('bundle', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='label_refreshes', to='build.bundle')),
                ('collection', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='label_refreshes', to='build.additionalcollections')),
            ],
            options={
                'indexes': [models.Index(fields=['bundle', 'collection'], name='build_netcd_bundle__3ec279_idx')],
            },
        ),
        migrations.RunPython(to_utf8mb4, migrations.RunPython.noop, elidable=False),
    ]
