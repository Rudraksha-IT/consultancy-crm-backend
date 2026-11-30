from __future__ import annotations

from django.urls import URLPattern, path

from clock_in.views import (
    ClockInView,
    ClockOutView,
    HolidaysView,
    HolidayView,
    MissedTimeView,
    MonthView,
    MyClockView,
    SetClockOutView,
    TeamMonthView,
    TeamNowView,
    WeeklyOffView,
    WorkingDayView,
)

urlpatterns: list[URLPattern] = [
    path("clock/", MyClockView.as_view(), name="clock"),
    path("clock/in/", ClockInView.as_view(), name="clock-in"),
    path("clock/out/", ClockOutView.as_view(), name="clock-out"),
    path("clock/month/", MonthView.as_view(), name="clock-month"),
    path("clock/team/", TeamMonthView.as_view(), name="clock-team"),
    path("clock/team/now/", TeamNowView.as_view(), name="clock-team-now"),
    path("clock/working-day/", WorkingDayView.as_view(), name="clock-working-day"),
    path("clock/days-off/", WeeklyOffView.as_view(), name="clock-days-off"),
    path("clock/holidays/", HolidaysView.as_view(), name="clock-holidays"),
    path("clock/holidays/<holiday:holiday_id>/", HolidayView.as_view(), name="clock-holiday"),
    path(
        "clock/sessions/<work_session:session_id>/clock-out/",
        SetClockOutView.as_view(),
        name="clock-set-clock-out",
    ),
    path(
        "clock/staff/<staff:staff_id>/missed-time/",
        MissedTimeView.as_view(),
        name="clock-missed-time",
    ),
]
