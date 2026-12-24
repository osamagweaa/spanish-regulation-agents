#!/usr/bin/env python3
"""Count a legal deadline forward from an event date.

    python3 tools/deadline.py 2027-03-02 20 --working             # 20 working days
    python3 tools/deadline.py 2027-03-02 15 --working --holidays 2027-03-19,2027-04-02
    python3 tools/deadline.py 2027-03-02 30                       # 30 calendar days
    python3 tools/deadline.py 2027-03-02 1 --months               # 1 month, date to date

The count starts the day AFTER the event. Working days skip Saturdays, Sundays
and the holidays you pass. This tool does not know any holiday calendar: national,
regional and LOCAL holidays all count, and you must supply them.

It is arithmetic, not legal advice. Which days count is set by the law that fixes
each deadline, and some deadlines have their own rules. The output therefore gives
a "safe" date as well: act by that one.
"""
import argparse
import calendar
import datetime as dt
import sys

SAFETY_DAYS = 3  # working days kept in hand for a holiday you did not know about


def parse_date(s):
    return dt.date.fromisoformat(s.strip())


def is_working(day, holidays):
    return day.weekday() < 5 and day not in holidays


def add_working_days(start, n, holidays=()):
    """The n-th working day after `start`. `start` itself is never counted."""
    if n < 1:
        raise ValueError("n must be at least 1")
    holidays = set(holidays)
    day, counted = start, 0
    while counted < n:
        day += dt.timedelta(days=1)
        if is_working(day, holidays):
            counted += 1
    return day


def add_calendar_days(start, n):
    if n < 1:
        raise ValueError("n must be at least 1")
    return start + dt.timedelta(days=n)


def add_months(start, n):
    """Date to date: the same day number n months later, or the month's last day."""
    if n < 1:
        raise ValueError("n must be at least 1")
    month0 = start.month - 1 + n
    year, month = start.year + month0 // 12, month0 % 12 + 1
    return dt.date(year, month, min(start.day, calendar.monthrange(year, month)[1]))


def step_back_working(day, n, holidays=()):
    holidays = set(holidays)
    counted = 0
    while counted < n:
        day -= dt.timedelta(days=1)
        if is_working(day, holidays):
            counted += 1
    return day


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("event", help="ISO date of the event that starts the clock, e.g. 2027-03-02")
    ap.add_argument("n", type=int, help="how many days or months")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--working", action="store_true", help="count working days")
    mode.add_argument("--months", action="store_true", help="count months, date to date")
    ap.add_argument("--holidays", default="", help="comma-separated ISO dates to skip (national, regional, local)")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    args = ap.parse_args(argv)

    event, today = parse_date(args.event), parse_date(args.today)
    holidays = {parse_date(h) for h in args.holidays.split(",") if h.strip()}

    if args.working:
        last, kind = add_working_days(event, args.n, holidays), "working days"
    elif args.months:
        last, kind = add_months(event, args.n), "month(s), date to date"
    else:
        last, kind = add_calendar_days(event, args.n), "calendar days"
    safe = step_back_working(last, SAFETY_DAYS, holidays)

    print(f"Event:        {event:%A %d %B %Y}")
    print(f"Deadline:     {args.n} {kind}")
    print(f"Last day:     {last:%A %d %B %Y}")
    print(f"Act by:       {safe:%A %d %B %Y}  ({SAFETY_DAYS} working days in hand)")
    left = (last - today).days
    print(f"From {today}: " + (f"{left} calendar days left" if left >= 0 else f"PASSED {-left} calendar days ago"))
    if args.working:
        print(f"Holidays skipped: {', '.join(sorted(h.isoformat() for h in holidays)) or 'NONE GIVEN. Add national, regional and local holidays or the last day may be wrong.'}")
    print("Confirm which days count in the law that sets this deadline before relying on the last day.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
