#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp)
trap 'rm -f "$work"' EXIT
python3 -B wallbrace.py > "$work"
diff -u wallbrace.txt "$work"
python3 -B -m unittest test_wallbrace
lean +leanprover/lean4:v4.36.0 WallBrace.lean
