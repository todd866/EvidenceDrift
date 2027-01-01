#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B crewcalendar.py > "$tmp"
diff -u crewcalendar.txt "$tmp"
python3 -B -m unittest test_crewcalendar
lean +leanprover/lean4:v4.36.0 CrewCalendar.lean
