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
tile=ETOPO_2022_v1_15s_S15E105_surface.tif
fetch "$tile" "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile"
fetch grid.tif 'https://warehouse.ausseabed.gov.au/geoserver/ows?service=WCS&version=1.0.0&request=GetCoverage&coverage=ausseabed:North_West_Shelf_DEM_Bathymetry__30m_2021_OV&CRS=EPSG:32750&BBOX=432000,7710000,498000,7758000&WIDTH=2200&HEIGHT=1600&FORMAT=GeoTIFF'
fetch ten.tif 'https://warehouse.ausseabed.gov.au/geoserver/ows?service=WCS&version=1.0.0&request=GetCoverage&coverage=ausseabed:North_West_Shelf_Satellite-derived_Bathymetry__10m_2020_OV&CRS=EPSG:32750&BBOX=444000,7720000,486000,7749000&WIDTH=4200&HEIGHT=2900&FORMAT=GeoTIFF'
run_grid(){
 uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"
}
run_grid islandcut.py "$work" > "$work/result"
diff -u islandcut.txt "$work/result"
run_grid -m unittest test_islandcut
lean +leanprover/lean4:v4.36.0 IslandCut.lean
