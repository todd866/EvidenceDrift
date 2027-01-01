#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for corner in N15E090 N15E105 N30E090 N30E105 N45E015 N45E030 N45E045 N30E045 N30E060; do
    tile=ETOPO_2022_v1_15s_${corner}_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    done
    curl -qfsSL --retry 2 https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_rivers_lake_centerlines.zip -o "$work/ne92.zip"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.12 --with pyflwdir==0.5.10 --with numpy==2.2.6 --with numba==0.61.2 --with scipy==1.15.3 --with pyshp==2.3.1 --with rasterio==1.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python tpltrunk.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u tpltrunk.txt "$work/report"
cmp tpltrunk.png "$work/chart.png"
run_python -m unittest test_tpltrunk
lean +leanprover/lean4:v4.36.0 TplTrunk.lean
