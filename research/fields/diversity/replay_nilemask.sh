#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for f in PMC4457944.1.pdf mmc1.pdf; do
        curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC4457944.1/$f" -o "$work/nile$f"
    done
fi
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 NILE_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with pymupdf==1.28.2 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python nilemask.py "$NILE_DIR" "$work/chart.png" > "$work/report"
diff -u nilemask.txt "$work/report"
cmp nilemask.png "$work/chart.png"
run_python -m unittest test_nilemask
lean +leanprover/lean4:v4.36.0 NileMask.lean
