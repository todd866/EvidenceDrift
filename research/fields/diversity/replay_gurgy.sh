#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10432279.1/41586_2023_6350_MOESM4_ESM.zip -o "$work/tables.zip"
uv run --python 3.13 --with openpyxl==3.1.5 python -B gurgy.py "$work/tables.zip" > "$work/result"
diff -u gurgy.txt "$work/result"
uv run --python 3.13 --with openpyxl==3.1.5 python -B -m unittest test_gurgy
lean +leanprover/lean4:v4.36.0 Gurgy.lean
