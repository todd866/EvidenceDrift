#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://data.mendeley.com/public-api/zip/8w93mxns6x/download/1 -o "$work/dibab.zip"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with pymupdf==1.28.2 --with matplotlib==3.10.8 python -B "$@"
}
run_python dibab.py "$HUB_DIR" "$work/map.png" > "$work/report"
diff -u dibab.txt "$work/report"
cmp dibab.png "$work/map.png"
run_python -m unittest test_dibab
lean +leanprover/lean4:v4.36.0 Dibab.lean
