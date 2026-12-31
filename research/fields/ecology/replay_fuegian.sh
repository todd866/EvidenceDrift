#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 fuegian.py > "$work/result"
diff -u fuegian.txt "$work/result"
python3 -m unittest test_fuegian
lean +leanprover/lean4:v4.36.0 Fuegian.lean
