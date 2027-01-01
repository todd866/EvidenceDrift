#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    tile=ETOPO_2022_v1_15s_N45E015_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
fi
export HUB_DIR="${1:-$work}"
export OPENBLAS_NUM_THREADS=1
(cd "$HUB_DIR" && sha256sum -c -) <<'HASHES'
b4983c653eeb75a5a88d0dd5887192f3416aefa211e147e17a0298404cf2d5ea  ETOPO_2022_v1_15s_N45E015_surface.tif
HASHES
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 --with pymupdf==1.28.2 python -B "$@"
}
run_python paglicci.py "$HUB_DIR" > "$work/report"
diff -u paglicci.txt "$work/report"
run_python -m unittest test_paglicci
lean +leanprover/lean4:v4.36.0 Paglicci.lean
