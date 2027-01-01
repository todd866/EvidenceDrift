#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC7295238.1
if [ "$#" -eq 0 ]; then
    mkdir "$work/sdg"
    curl -qfsSL --retry 2 "$base/PMC7295238.1.txt" -o "$work/sdg/one"
    curl -qfsSL --retry 2 "$base/pone.0234576.s001.xlsx" -o "$work/sdg/one.xlsx"
    curl -qfsSL --retry 2 https://d-nb.info/120008733X/34 -o "$work/sdg/history.pdf"
    curl -qfsSL --retry 2 https://www.intcal.org/curves/intcal20.14c -o "$work/intcal20"
fi
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python -B "$@"
}
run_python sdgone.py "${1:-$work/sdg}" > "$work/report"
diff -u sdgone.txt "$work/report"
run_python -m unittest test_sdgone test_sdg
lean +leanprover/lean4:v4.36.0 SdgOne.lean
