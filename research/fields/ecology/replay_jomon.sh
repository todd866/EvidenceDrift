#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 jomon.py > "$work/result"
diff -u jomon.txt "$work/result"
python3 -m unittest test_jomon
lean +leanprover/lean4:v4.36.0 Jomon.lean
