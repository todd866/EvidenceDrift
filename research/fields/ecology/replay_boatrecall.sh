#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -B boatrecall.py > "$work/report"
diff -u boatrecall.txt "$work/report"
python3 -B -m unittest test_boatrecall
lean +leanprover/lean4:v4.36.0 BoatRecall.lean
