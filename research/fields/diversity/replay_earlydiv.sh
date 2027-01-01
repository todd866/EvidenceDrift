#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for pair in 1.pdf 5.xlsx; do
        curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM${pair%.*}_ESM.${pair#*.}" -o "$work/rs$pair"
    done
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.28.2 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python earlydiv.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u earlydiv.txt "$work/report"
cmp earlydiv.png "$work/chart.png"
run_python -m unittest test_earlydiv
lean +leanprover/lean4:v4.36.0 EarlyDiv.lean
