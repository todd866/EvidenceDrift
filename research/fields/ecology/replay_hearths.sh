#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 hearths.py > "$work/result"
diff -u hearths.txt "$work/result"
python3 -m unittest test_hearths
lean +leanprover/lean4:v4.36.0 Hearths.lean
