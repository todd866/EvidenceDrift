#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-70681-z/MediaObjects/41467_2026_70681_MOESM1_ESM.pdf" -o "$work/buhs.pdf"
    curl -qfsSL --retry 2 https://link.springer.com/content/pdf/10.1007/s12520-025-02191-w.pdf -o "$work/boof.pdf"
    tile=ETOPO_2022_v1_15s_N30E045_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export BUHAIS_ROUTE="$work/path"
g++ -std=c++17 -O2 buhais_route.cpp -o "$BUHAIS_ROUTE"
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python buhais.py "${1:-$work}" "$work/map.png" > "$work/report"
diff -u buhais.txt "$work/report"
cmp buhais.png "$work/map.png"
run_python -m unittest test_buhais
lean +leanprover/lean4:v4.36.0 Buhais.lean
