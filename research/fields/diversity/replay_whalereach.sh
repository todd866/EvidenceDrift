#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://www.north-slope.org/wp-content/uploads/2022/03/Braund_AEWC16_Bowhead_Sharing_Report_5-23-18.pdf' -o "$work/table.pdf"
export REACH_PDF="$work/table.pdf"
uv run --python 3.13 --with pymupdf==1.26.5 python -B whalereach.py "$REACH_PDF" > "$work/report"
diff -u whalereach.txt "$work/report"
uv run --python 3.13 --with pymupdf==1.26.5 python -B -m unittest test_whalereach
lean +leanprover/lean4:v4.36.0 WhaleReach.lean
