#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B -m unittest test_carnivoregap
lean +leanprover/lean4:v4.36.0 CarnivoreGap.lean
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B carnivoregap.py > "$tmp"
diff -u carnivoregap.txt "$tmp"
