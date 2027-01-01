#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 https://www.giahs-minabetanabe.jp/erahs/assets/pdf/Symposium3_YooChul_In.pdf -o "$work/table.pdf"
echo "8fa2a37e9f2aaa0d4f8b13d80ea9c0c9a72e44c1e3aafd7015017098117fa6e4  $work/table.pdf" | sha256sum -c -
uv run --python 3.13 --with pymupdf==1.26.5 python -B cohorts.py "$work/table.pdf" > "$work/report"
diff -u cohorts.txt "$work/report"
lean +leanprover/lean4:v4.36.0 Cohorts.lean
