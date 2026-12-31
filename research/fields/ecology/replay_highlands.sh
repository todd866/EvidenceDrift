#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PDF="$tmp/paper.pdf" AGES="$tmp/ages.xlsx"
curl -qfsSL --retry 2 https://sites.lsa.umich.edu/brianstewart/wp-content/uploads/sites/1097/2023/06/Stewart_etal_2020PNAS.pdf -o "$PDF"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx -o "$AGES"
uv run --with openpyxl==3.1.5 --with pymupdf==1.28.2 python -B highlands.py "$PDF" "$AGES" > "$tmp/out"
diff -u highlands.txt "$tmp/out"
uv run --with openpyxl==3.1.5 --with pymupdf==1.28.2 python -B -m unittest test_highlands
lean +leanprover/lean4:v4.36.0 Highlands.lean
