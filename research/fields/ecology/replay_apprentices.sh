#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 apprentices.py > "$work/result"
diff -u apprentices.txt "$work/result"
python3 -m unittest test_apprentices
lean +leanprover/lean4:v4.36.0 Apprentices.lean
