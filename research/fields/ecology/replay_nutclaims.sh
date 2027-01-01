#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B nutclaims.py > "$tmp"
diff -u nutclaims.txt "$tmp"
python3 -B -m unittest test_nutclaims
lean +leanprover/lean4:v4.36.0 NutClaims.lean
