#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp)
trap 'rm -f "$work"' EXIT
python3 -B wallbudget.py > "$work"
diff -u wallbudget.txt "$work"
python3 -B -m unittest test_wallbudget
lean +leanprover/lean4:v4.36.0 WallBudget.lean
