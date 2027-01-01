#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    tile=ETOPO_2022_v1_15s_N30E045_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
    for place in sohar dibab; do
        if [ "$place" = sohar ]; then coord=N24_00_E056_00; else coord=N23_00_E059_00; fi
        tile=Copernicus_DSM_COG_10_${coord}_DEM
        curl -qfsSL --retry 2 "https://copernicus-dem-30m.s3.amazonaws.com/$tile/$tile.tif" -o "$work/$place.tif"
    done
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python arabshore.py "$HUB_DIR" "$work/map.png" > "$work/report"
diff -u arabshore.txt "$work/report"
cmp arabshore.png "$work/map.png"
run_python -m unittest test_arabshore
lean +leanprover/lean4:v4.36.0 ArabShore.lean
