#!/usr/bin/env python3
"""Offline tests for tools/. No network. Run: python3 tests/test_tools.py"""
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))

import boe_article as boe  # noqa: E402
import deadline as dl  # noqa: E402

FIXTURE = open(os.path.join(HERE, "fixtures", "et-a53.xml"), encoding="utf-8").read()
D = dt.date


def test_parse_finds_every_version_oldest_first():
    v = boe.parse(FIXTURE)
    assert len(v) == 7
    assert [x["in_force"] for x in v] == sorted(x["in_force"] for x in v)


def test_current_is_the_latest_in_force():
    v = boe.parse(FIXTURE)
    cur = boe.current(v, "2026-12-24")
    assert cur["in_force"] == "2025-04-03"
    assert cur["changed_by"] == "BOE-A-2025-76"
    assert any("veinte días por año de servicio" in line for line in cur["text"])


def test_current_ignores_a_version_not_yet_in_force():
    v = boe.parse(FIXTURE)
    assert boe.current(v, "2025-04-02")["in_force"] < "2025-04-03"
    assert [p["in_force"] for p in boe.pending(v, "2025-04-02")] == ["2025-04-03"]


def test_notes_are_kept_apart_from_the_article_text():
    cur = boe.current(boe.parse(FIXTURE), "2026-12-24")
    assert cur["notes"], "change notes missing"
    assert not any(line.startswith("Se modifica") for line in cur["text"])


def test_empty_response_is_an_error_not_an_empty_article():
    for bad in ["", "<response><status><code>404</code></status></response>", "<html>error</html>"]:
        try:
            boe.parse(bad)
        except ValueError:
            continue
        raise AssertionError(f"parsed nothing as something: {bad!r}")


def test_url_shape():
    assert boe.url_for("BOE-A-2015-11430", "a59").endswith("/id/BOE-A-2015-11430/texto/bloque/a59")


def test_working_days_skip_weekends_and_start_the_next_day():
    # Monday 1 March 2027 + 1 working day = Tuesday
    assert dl.add_working_days(D(2027, 3, 1), 1) == D(2027, 3, 2)
    # Friday + 1 = Monday
    assert dl.add_working_days(D(2027, 3, 5), 1) == D(2027, 3, 8)
    # 20 working days from Monday 1 March 2027 = Monday 29 March 2027
    assert dl.add_working_days(D(2027, 3, 1), 20) == D(2027, 3, 29)


def test_holidays_push_the_last_day():
    plain = dl.add_working_days(D(2027, 3, 1), 20)
    with_h = dl.add_working_days(D(2027, 3, 1), 20, {D(2027, 3, 19)})
    assert with_h == D(2027, 3, 30) and with_h > plain
    # a holiday on a weekend changes nothing
    assert dl.add_working_days(D(2027, 3, 1), 20, {D(2027, 3, 20)}) == plain


def test_event_day_is_never_counted():
    assert dl.add_calendar_days(D(2027, 1, 31), 15) == D(2027, 2, 15)


def test_months_are_date_to_date_and_clamp():
    assert dl.add_months(D(2027, 1, 15), 1) == D(2027, 2, 15)
    assert dl.add_months(D(2027, 1, 31), 1) == D(2027, 2, 28)
    assert dl.add_months(D(2027, 12, 10), 2) == D(2028, 2, 10)


def test_safe_date_is_before_the_last_day():
    last = dl.add_working_days(D(2027, 3, 1), 20)
    assert dl.step_back_working(last, 3) == D(2027, 3, 24)


def test_zero_or_negative_counts_are_refused():
    for fn in (lambda: dl.add_working_days(D(2027, 3, 1), 0), lambda: dl.add_calendar_days(D(2027, 3, 1), 0),
               lambda: dl.add_months(D(2027, 3, 1), -1)):
        try:
            fn()
        except ValueError:
            continue
        raise AssertionError("accepted a count below 1")


def main():
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  pass  {name}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"  FAIL  {name}: {type(e).__name__}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
