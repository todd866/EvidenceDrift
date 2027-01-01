#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11009077.1/NIHMS1961394-supplement-Supplementary_Data.xlsx -o "$work/sq.xlsx"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11009077.1/NIHMS1961394-supplement-Supplementary_Information.pdf -o "$work/sq.pdf"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg SOQTRADE_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with openpyxl==3.1.5 --with matplotlib==3.10.8 python -B "$@"
}
run_python soqtrade.py "$SOQTRADE_DIR" "$work/chart.png" > "$work/report"
diff -u soqtrade.txt "$work/report"
cmp soqtrade.png "$work/chart.png"
run_python -m unittest test_soqtrade
lean +leanprover/lean4:v4.36.0 SoqTrade.lean
