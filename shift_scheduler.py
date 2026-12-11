#!/usr/bin/env python3
"""Shift Scheduler - build a fair weekly shift rota for a team.

Assigns Morning / Evening / Night shifts across a week, spreading shifts
evenly, honouring days off, and never giving the same person two shifts
in one day.

Examples:
    python3 shift_scheduler.py --staff Alice Bob Carol Dan --days 7
    python3 shift_scheduler.py --staff Alice Bob Carol --days 7 --off Alice:Mon Bob:Fri
    python3 shift_scheduler.py --staff Alice Bob Carol Dan --days 7 --shifts Morning Evening
"""

import argparse
import sys
from collections import Counter
from datetime import date, timedelta

DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DEFAULT_SHIFTS = ["Morning", "Evening", "Night"]


def parse_days_off(texts):
    """Parse ['Alice:Mon', 'Bob:Fri,Sat'] into {person: {day names}}."""
    days_off = {}
    for item in texts or []:
        if ":" not in item:
            raise ValueError(f"Bad --off entry '{item}'. Use Name:Mon or Name:Mon,Fri.")
        name, days = item.split(":", 1)
        days_off.setdefault(name.strip(), set()).update(
            d.strip().title()[:3] for d in days.split(",") if d.strip()
        )
    return days_off


def build_rota(staff, days=7, shifts=None, days_off=None, start=None):
    """Build a rota: list of (date, day name, {shift: person})."""
    shifts = shifts or DEFAULT_SHIFTS
    days_off = days_off or {}
    start = start or date.today()
    counts = Counter()
    rota = []
    for offset in range(days):
        day = start + timedelta(days=offset)
        day_name = DAY_NAMES[day.weekday()]
        assignments = {}
        used_today = set()
        for shift in shifts:
            candidates = [
                person for person in staff
                if person not in used_today and day_name not in days_off.get(person, set())
            ]
            if not candidates:
                assignments[shift] = "-"
                continue
            # Pick the person with the fewest shifts so far (fair spread).
            person = min(candidates, key=lambda p: (counts[p], staff.index(p)))
            assignments[shift] = person
            counts[person] += 1
            used_today.add(person)
        rota.append((day, day_name, assignments))
    return rota, counts


def show(rota, counts, shifts):
    width = max(len(s) for s in shifts)
    print()
    for day, day_name, assignments in rota:
        parts = "  ".join(f"{shift:<{width}}: {assignments[shift]}" for shift in shifts)
        print(f"{day} ({day_name})  {parts}")
    print("\nShifts per person:")
    for person, count in sorted(counts.items()):
        print(f"  {person}: {count}")
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build a fair weekly shift rota for a team.")
    parser.add_argument("--staff", nargs="+", required=True, help="Staff names")
    parser.add_argument("--days", type=int, default=7, help="Number of days (default: 7)")
    parser.add_argument("--shifts", nargs="+", default=DEFAULT_SHIFTS,
                        help="Shift names (default: Morning Evening Night)")
    parser.add_argument("--off", nargs="*", default=[],
                        help="Days off, e.g. Alice:Mon Bob:Fri,Sat")
    parser.add_argument("--start", help="Start date YYYY-MM-DD (default: today)")
    args = parser.parse_args(argv)

    if args.days < 1 or args.days > 31:
        print("Error: --days must be 1-31.")
        return 1
    if len(args.staff) < len(args.shifts):
        print("Warning: fewer staff than shifts per day - some shifts will be unfilled.")

    try:
        days_off = parse_days_off(args.off)
        start = date.fromisoformat(args.start) if args.start else date.today()
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1

    rota, counts = build_rota(args.staff, args.days, args.shifts, days_off, start)
    show(rota, counts, args.shifts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
