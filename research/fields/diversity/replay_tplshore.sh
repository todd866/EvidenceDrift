#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for corner in N15E090 N15E105 N30E090 N30E105; do
    tile=ETOPO_2022_v1_15s_${corner}_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    done
    base=https://pmc-oa-opendata.s3.amazonaws.com/PMC10264382.1
    curl -qfsSL --retry 2 "$base/PMC10264382.1.txt" -o "$work/tpl90.txt"
    curl -qfsSL --retry 2 "$base/41467_2023_38715_MOESM5_ESM.zip" -o "$work/tpl5.zip"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pillow==13.0.0 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python tplshore.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u tplshore.txt "$work/report"
cmp tplshore.png "$work/chart.png"
run_python -m unittest test_tplshore
lean +leanprover/lean4:v4.36.0 TplShore.lean
