#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B capfood.py > "$tmp/report"
diff -u capfood.txt "$tmp/report"
python3 -B -m unittest test_capfood
lean +leanprover/lean4:v4.36.0 CapFood.lean
