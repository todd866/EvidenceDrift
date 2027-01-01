#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    base=https://pmc-oa-opendata.s3.amazonaws.com/PMC12367555.1
    curl -qfsSL --retry 2 "$base/PMC12367555.1.pdf" -o "$work/nuw.pdf"
    curl -qfsSL --retry 2 "$base/41586_2025_9195_MOESM4_ESM.xlsx" -o "$work/niletime.xlsx"
fi
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 NILE_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with pymupdf==1.28.2 --with scipy==1.17.1 --with openpyxl==3.1.5 --with matplotlib==3.10.8 python -B "$@"
}
run_python niletime.py "$NILE_DIR" "$work/chart.png" > "$work/report"
diff -u niletime.txt "$work/report"
cmp niletime.png "$work/chart.png"
run_python -m unittest test_niletime
lean +leanprover/lean4:v4.36.0 NileTime.lean
