#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913'
curl -qfsSL --retry 3 "${base}_Data_file_S1.xlsx" -o "$work/S1.xlsx"
curl -qfsSL --retry 3 "${base}_SM.pdf" -o "$work/sm.pdf"
run_python(){
  uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.26.5 python -B "$@"
}
run_python crosswait.py "$work/S1.xlsx" "$work/sm.pdf" > "$work/report"
diff -u crosswait.txt "$work/report"
run_python -m unittest test_crosswait
lean +leanprover/lean4:v4.36.0 CrossWait.lean
