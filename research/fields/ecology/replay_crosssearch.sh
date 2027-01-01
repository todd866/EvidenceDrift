#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913'
curl -qfsSL --retry 3 "${base}_Data_file_S1.xlsx" -o "$work/S1.xlsx"
curl -qfsSL --retry 3 "${base}_Data_file_S2.xlsx" -o "$work/S2.xlsx"
run_python(){
  uv run --python 3.13 --with numpy==2.4.3 --with openpyxl==3.1.5 --with pymupdf==1.26.5 python -B "$@"
}
export OPENBLAS_NUM_THREADS=1
run_python crosssearch.py "$work/S1.xlsx" > "$work/report"
diff -u crosssearch.txt "$work/report"
run_python -m unittest test_crosssearch
lean +leanprover/lean4:v4.36.0 CrossSearch.lean
