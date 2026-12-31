#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 estuary.py > "$work/result"
diff -u estuary.txt "$work/result"
python3 -m unittest test_estuary
lean +leanprover/lean4:v4.36.0 Estuary.lean
