#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -B boatbalance.py > "$work/report"
diff -u boatbalance.txt "$work/report"
python3 -B -m unittest test_boatbalance
lean +leanprover/lean4:v4.36.0 BoatBalance.lean
