#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_rivers_lake_centerlines.zip -o "$work/ne92.zip"
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_10m_p.grd -o "$work/earth.grd"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with pyshp==2.3.1 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python gulfrelay.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u gulfrelay.txt "$work/report"
cmp gulfrelay.png "$work/chart.png"
run_python -m unittest test_gulfrelay
lean +leanprover/lean4:v4.36.0 GulfRelay.lean
