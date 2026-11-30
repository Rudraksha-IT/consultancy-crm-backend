"""Work From Home is gone (clock in from anywhere, 2026-11-30): its notifications are deleted.

The column and constraints stay in the database for one release, so the backend that is live
while this runs keeps working (ADR 0024: remove in a later deploy). Ticket 04 drops them.
"""

from __future__ import annotations

from django.apps.registry import Apps
from django.conf import settings
from django.db import migrations, models
from django.db.backends.base.schema import BaseDatabaseSchemaEditor

WORK_FROM_HOME_KINDS = (
    "work_from_home_asked",
    "work_from_home_approved",
    "work_from_home_declined",
    "work_from_home_set",
)


def delete_work_from_home_notifications(
    apps: Apps, schema_editor: BaseDatabaseSchemaEditor | None
) -> None:
    """Delete every Work From Home notification; nothing else is touched."""
    notification = apps.get_model("notifications", "Notification")
    notification.objects.filter(kind__in=WORK_FROM_HOME_KINDS).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("notifications", "0005_public_id"),
        ("students", "0009_student_priority"),
        ("tasks", "0005_public_id"),
        ("transfer_requests", "0002_public_id"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(delete_work_from_home_notifications, migrations.RunPython.noop),
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.RemoveConstraint(
                    model_name="notification",
                    name="notifications_known_kind",
                ),
                migrations.RemoveConstraint(
                    model_name="notification",
                    name="notifications_about_one_thing",
                ),
                migrations.RemoveField(
                    model_name="notification",
                    name="work_from_home",
                ),
                migrations.AlterField(
                    model_name="notification",
                    name="kind",
                    field=models.CharField(
                        choices=[
                            ("assigned", "Assigned"),
                            ("due_today", "Due Today"),
                            ("overdue", "Overdue"),
                            ("transfer_asked", "Transfer Asked"),
                            ("transfer_approved", "Transfer Approved"),
                            ("transfer_declined", "Transfer Declined"),
                            ("bin_added", "Bin Added"),
                            ("bin_restored", "Bin Restored"),
                            ("bin_deleted", "Bin Deleted"),
                        ],
                        max_length=30,
                    ),
                ),
                migrations.AddConstraint(
                    model_name="notification",
                    constraint=models.CheckConstraint(
                        condition=models.Q(
                            (
                                "kind__in",
                                [
                                    "assigned",
                                    "due_today",
                                    "overdue",
                                    "transfer_asked",
                                    "transfer_approved",
                                    "transfer_declined",
                                    "bin_added",
                                    "bin_restored",
                                    "bin_deleted",
                                ],
                            )
                        ),
                        name="notifications_known_kind",
                    ),
                ),
                migrations.AddConstraint(
                    model_name="notification",
                    constraint=models.CheckConstraint(
                        condition=models.Q(
                            models.Q(
                                ("kind__in", ("assigned", "due_today", "overdue")),
                                ("task__isnull", False),
                                ("transfer_request__isnull", True),
                            ),
                            models.Q(
                                (
                                    "kind__in",
                                    ("transfer_asked", "transfer_approved", "transfer_declined"),
                                ),
                                ("task__isnull", True),
                                ("transfer_request__isnull", False),
                            ),
                            models.Q(
                                ("kind__in", ("bin_added", "bin_restored", "bin_deleted")),
                                ("student__isnull", False),
                                ("task__isnull", True),
                                ("transfer_request__isnull", True),
                            ),
                            _connector="OR",
                        ),
                        name="notifications_about_one_thing",
                    ),
                ),
            ],
            database_operations=[],
        ),
    ]
