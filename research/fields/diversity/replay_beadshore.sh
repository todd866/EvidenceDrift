#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for curve in marine20 intcal20; do curl -qfsSL --retry 2 "https://intcal.org/curves/$curve.14c" -o "$work/$curve.14c"; done
    base=https://static-content.springer.com/esm/art%3A10.1038%2Fs41562-023-01803-6/MediaObjects/41562_2023_1803_MOESM
    for i in 3 4 5 6; do curl -qfsSL --retry 2 "${base}${i}_ESM.xlsx" -o "$work/b76$i.xlsx"; done
    for lat in 45 60; do
        tile=ETOPO_2022_v1_15s_N${lat}W015_surface.tif
        curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    done
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_06m_p.grd -o "$work/earth68.grd"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python beadtime.py "$HUB_DIR" "$work/time.png" > "$work/time"
diff -u beadtime.txt "$work/time"
cmp beadtime.png "$work/time.png"
run_python beadshore.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u beadshore.txt "$work/report"
cmp beadshore.png "$work/chart.png"
run_python -m unittest test_beadshore
lean +leanprover/lean4:v4.36.0 BeadShore.lean
