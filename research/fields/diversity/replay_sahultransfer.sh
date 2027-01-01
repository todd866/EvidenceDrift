#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tile=ETOPO_2022_v1_15s_N00E120_surface.tif
if [ -n "${FORDATA_GRID:-}" ]; then
    cp "$FORDATA_GRID/n120" "$work/tile"
else
    curl -qfsSL --retry 3 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/tile"
fi
run_grid(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"
}
run_grid sahultransfer.py "$work/tile" > "$work/result"
diff -u sahultransfer.txt "$work/result"
run_grid -m unittest test_sahultransfer
lean +leanprover/lean4:v4.36.0 SahulTransfer.lean
