"""Work From Home dates are gone (ADR 0028, 2026-11-30); first only from the code.

Their notifications go first (notifications 0006). The table, the Work Session's flag and the
Office Networks' table stay in the database for one release, so the backend that is live while
this runs keeps working (ADR 0024: remove in a later deploy); ticket 04 drops them. The flag gets
a database default so new Work Sessions, which no longer set it, can still be saved.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("clock_in", "0005_public_id"),
        ("notifications", "0006_remove_work_from_home"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.RemoveField(
                    model_name="worksession",
                    name="work_from_home",
                ),
                migrations.DeleteModel(
                    name="WorkFromHome",
                ),
            ],
            database_operations=[
                migrations.RunSQL(
                    "ALTER TABLE clock_in_worksession ALTER COLUMN work_from_home SET DEFAULT false",
                    reverse_sql=(
                        "ALTER TABLE clock_in_worksession ALTER COLUMN work_from_home DROP DEFAULT"
                    ),
                ),
            ],
        ),
    ]
