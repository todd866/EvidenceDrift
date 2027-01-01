#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B reefclock.py > "$out"
diff -u reefclock.txt "$out"
python3 -B -m unittest test_reefclock
lean +leanprover/lean4:v4.36.0 ReefClock.lean
