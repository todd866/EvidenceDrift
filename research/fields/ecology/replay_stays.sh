#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 stays.py > "$work/result"
diff -u stays.txt "$work/result"
python3 -m unittest test_stays
lean +leanprover/lean4:v4.36.0 Stays.lean
