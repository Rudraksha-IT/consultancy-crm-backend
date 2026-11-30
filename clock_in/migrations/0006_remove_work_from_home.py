"""Work From Home dates and the Office Networks are gone (ADR 0028, 2026-11-30).

Their notifications go first (notifications 0006). The `office_networks` app was removed, so its
table is dropped here, in every office's schema. Work Sessions stay; only their "Home" flag goes.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("clock_in", "0005_public_id"),
        ("notifications", "0006_remove_work_from_home"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="worksession",
            name="work_from_home",
        ),
        migrations.DeleteModel(
            name="WorkFromHome",
        ),
        migrations.RunSQL(
            "DROP TABLE IF EXISTS office_networks_officenetwork",
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]
