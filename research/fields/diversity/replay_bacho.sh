#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf -o "$work/bk.pdf"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg BACHO_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python bacho.py "$BACHO_DIR" "$work/chart.png" > "$work/report"
diff -u bacho.txt "$work/report"
cmp bacho.png "$work/chart.png"
run_python -m unittest test_bacho
lean +leanprover/lean4:v4.36.0 Bacho.lean
