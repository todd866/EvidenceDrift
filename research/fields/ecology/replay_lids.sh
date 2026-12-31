#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 lids.py > "$work/result"
diff -u lids.txt "$work/result"
python3 -m unittest test_lids
lean +leanprover/lean4:v4.36.0 Lids.lean
