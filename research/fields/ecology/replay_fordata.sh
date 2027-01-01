#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for west in 120 135; do
    tile="ETOPO_2022_v1_15s_N00E${west}_surface.tif"
    if [ -n "${FORDATA_GRID:-}" ]; then
        cp "$FORDATA_GRID/n$west" "$work/n$west"
    else
        curl -qfsSL --retry 3 --max-time 300 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/n$west"
    fi
done
run_grid(){
 uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"
}
run_grid fordata.py "$work" > "$work/result"
diff -u fordata.txt "$work/result"
run_grid -m unittest test_fordata
lean +leanprover/lean4:v4.36.0 Fordata.lean
