#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    base=https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM
    curl -qfsSL --retry 2 "${base}1_ESM.pdf" -o "$work/post75.pdf"
    curl -qfsSL --retry 2 "${base}5_ESM.xlsx" -o "$work/post745.xlsx"
fi
export HUB_DIR="${1:-$work}" OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with matplotlib==3.10.8 python -B "$@"
}
run_python mortuary.py "${1:-$work}" "$work/chart.png" > "$work/report"
diff -u mortuary.txt "$work/report"
cmp mortuary.png "$work/chart.png"
run_python -m unittest test_mortuary
lean +leanprover/lean4:v4.36.0 Mortuary.lean
