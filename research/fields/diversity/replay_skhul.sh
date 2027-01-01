#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    tile=ETOPO_2022_v1_15s_N45E030_surface.tif
    curl -qfsSL --retry 2 https://in-africa.org/wp-content/uploads/2012/12/Vanhaeren-et-al-2006-Science-MP-shell-beads-Israel-and-Algeria.pdf -o "$work/sk79.pdf"
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    curl -qfsSL --retry 2 https://ars.els-cdn.com/content/image/1-s2.0-S0277379123004274-gr41_lrg.jpg -o "$work/qfig78.jpg"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with pillow==13.0.0 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python skhul.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u skhul.txt "$work/report"
cmp skhul.png "$work/chart.png"
run_python -m unittest test_skhul
lean +leanprover/lean4:v4.36.0 Skhul.lean
