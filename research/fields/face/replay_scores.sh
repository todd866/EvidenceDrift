#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC11306383.1/PMC11306383.1
export PDF="$tmp/article.pdf" XML="$tmp/article.xml" OPENBLAS_NUM_THREADS=1
curl -qfsSL --retry 2 "$base.pdf" -o "$PDF"
curl -qfsSL --retry 2 "$base.xml" -o "$XML"
uv run --with pymupdf==1.28.2 python -B scores.py "$PDF" "$XML" > "$tmp/out"
diff -u scores.txt "$tmp/out"
uv run --with pymupdf==1.28.2 --with scipy==1.18.1 python -B -m unittest test_scores
lean +leanprover/lean4:v4.36.0 Scores.lean
