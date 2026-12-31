#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 ajvide.py > "$work/result"
diff -u ajvide.txt "$work/result"
python3 -m unittest test_ajvide
lean +leanprover/lean4:v4.36.0 Ajvide.lean
