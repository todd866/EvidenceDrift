#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
fetch(){
    if [ -n "${ISLAND_DATA:-}" ]; then cp "$ISLAND_DATA/$1" "$work/$1"
    else curl -qfsSL --retry 3 --max-time 240 "$2" -o "$work/$1"
    fi
}
fetch grid.tif 'https://warehouse.ausseabed.gov.au/geoserver/ows?service=WCS&version=1.0.0&request=GetCoverage&coverage=ausseabed:North_West_Shelf_DEM_Bathymetry__30m_2021_OV&CRS=EPSG:32750&BBOX=432000,7710000,498000,7758000&WIDTH=2200&HEIGHT=1600&FORMAT=GeoTIFF'
run_grid(){
 uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"
}
export CYCLE_LIB="$work/cycle.so"
g++ -std=c++17 -Wall -Wextra -O3 -shared -fPIC tidewalk.cpp -o "$CYCLE_LIB"
run_grid -m unittest test_tidewalk
lean +leanprover/lean4:v4.36.0 TideWalk.lean
run_grid tidewalk.py "$CYCLE_LIB" "$work" > "$work/result"
diff -u tidewalk.txt "$work/result"
