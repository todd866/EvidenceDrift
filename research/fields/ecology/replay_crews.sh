#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 crews.py > "$work/result"
diff -u crews.txt "$work/result"
python3 -m unittest test_crews
lean +leanprover/lean4:v4.36.0 Crews.lean
