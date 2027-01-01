#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp)
trap 'rm -f "$work"' EXIT
python3 -B shorestatus.py > "$work"
diff -u shorestatus.txt "$work"
python3 -B -m unittest test_shorestatus
lean +leanprover/lean4:v4.36.0 ShoreStatus.lean
