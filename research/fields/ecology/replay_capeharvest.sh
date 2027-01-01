#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -B capeharvest.py > "$work/report"
diff -u capeharvest.txt "$work/report"
python3 -B -m unittest test_capeharvest
lean +leanprover/lean4:v4.36.0 CapeHarvest.lean
