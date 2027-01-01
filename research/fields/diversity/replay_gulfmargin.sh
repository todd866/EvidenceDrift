#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx -o "$work/hub.xlsx"
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_10m_p.grd -o "$work/earth.grd"
    tile=ETOPO_2022_v1_15s_N30E045_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python gulfmargin.py "${1:-$work}" "$work/map.png" > "$work/report"
diff -u gulfmargin.txt "$work/report"
cmp gulfmargin.png "$work/map.png"
run_python -m unittest test_gulfmargin
lean +leanprover/lean4:v4.36.0 GulfMargin.lean
