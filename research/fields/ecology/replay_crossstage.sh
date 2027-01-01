#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913'
curl -qfsSL --retry 3 "${base}_Data_file_S1.xlsx" -o "$work/S1.xlsx"
curl -qfsSL --retry 3 "${base}_Data_file_S2.xlsx" -o "$work/S2.xlsx"
run_python(){
  uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.26.5 python -B "$@"
}
run_python crossstage.py "$work" > "$work/report"
diff -u crossstage.txt "$work/report"
run_python -m unittest test_crossstage
lean +leanprover/lean4:v4.36.0 CrossStage.lean
