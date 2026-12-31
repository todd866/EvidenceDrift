#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 tides.py > "$work/result"
diff -u tides.txt "$work/result"
python3 -m unittest test_tides
lean +leanprover/lean4:v4.36.0 Tides.lean
