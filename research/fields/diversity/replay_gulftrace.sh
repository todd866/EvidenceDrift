#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    tile=ETOPO_2022_v1_15s_N30E045_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    tile=ETOPO_2022_v1_15s_N30E045_surface_sid.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_sid_gtif/$tile" -o "$work/$tile"
    for id in 112759 112760 112761; do
        curl -qfsSL --retry 2 "https://doi.pangaea.de/10.1594/PANGAEA.$id?format=textfile" -o "$work/$id.tab"
    done
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with scikit-image==0.26.0 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python gulftrace.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u gulftrace.txt "$work/report"
cmp gulftrace.png "$work/chart.png"
run_python -m unittest test_gulftrace
lean +leanprover/lean4:v4.36.0 GulfTrace.lean
