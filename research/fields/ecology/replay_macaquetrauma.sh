#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B macaquetrauma.py > "$tmp"
diff -u macaquetrauma.txt "$tmp"
python3 -B -m unittest test_macaquetrauma
lean +leanprover/lean4:v4.36.0 MacaqueTrauma.lean
