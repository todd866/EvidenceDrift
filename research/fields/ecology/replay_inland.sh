#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 inland.py > "$work/result"
diff -u inland.txt "$work/result"
python3 -m unittest test_inland
lean +leanprover/lean4:v4.36.0 Inland.lean
