#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp)
trap 'rm -f "$work"' EXIT
python3 -B tideorder.py > "$work"
diff -u tideorder.txt "$work"
python3 -B -m unittest test_tideorder
lean +leanprover/lean4:v4.36.0 TideOrder.lean
