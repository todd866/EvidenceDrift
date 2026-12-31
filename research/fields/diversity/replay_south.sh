#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
# Importing south runs the analysis once. unittest writes its report to stderr.
uv run --with openpyxl==3.1.5 --with pymupdf==1.28.2 --with scipy==1.18.1 python -B -m unittest test_south > "$tmp"
diff -u south.txt "$tmp"
lean +leanprover/lean4:v4.36.0 South.lean
