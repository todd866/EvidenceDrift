#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tile=ETOPO_2022_v1_15s_S30E015_surface.tif
fetch_cape(){
 if [ -n "${CAPE_DATA:-}" ]; then cp "$CAPE_DATA/$1" "$work/$1"
 else curl -qfsSL --retry 2 "$2/${4:-$1}" -o "$work/$1"
 fi
 printf '%s  %s\n' "$3" "$work/$1" | sha256sum -c -
}
fetch_cape "$tile" https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif c94ed6b8e05de0fd33f3bce7f4d9a97b19d0f7ab00754fbca1fc1d82c4591f7b
fetch_cape spratt2016.txt https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016 4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c
fetch_cape world.tif https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map 5b54d28add3274e12c5e00c0a5a1f7dc1117882321da3dfe126cdbcc7735ef73 ESA_WorldCover_10m_2021_v200_S36E024_Map.tif
fetch_cape sid.tif https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_sid_gtif bc8c12dda359b5f2e7e29bce8656321455c31a38e08528699d30e8c039b528f3 ETOPO_2022_v1_15s_S30E015_surface_sid.tif
fetch_cape cop.tif https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_S35_00_E024_00_DEM 056117e28a9602c0231b4453ee8258e5e2a42317f1e3aa64acc278be1dd2edb4 Copernicus_DSM_COG_10_S35_00_E024_00_DEM.tif
fetch_cape dor.pdf https://wiredspace.wits.ac.za/server/api/core/bitstreams/1c91a9a7-cbe0-4749-abc3-ac61947ddd86 d7a496c57e0d04aa86d2c31d561a06c5058f0f7c04d9927273e34058deb28d5b content
export OPENBLAS_NUM_THREADS=1 CAPE_DATA="$work"
run_cape_python(){
 uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"
}
run_cape_python capedepth.py "$work" > "$work/result"
diff -u capedepth.txt "$work/result"
run_cape_python -m unittest test_capedepth
lean +leanprover/lean4:v4.36.0 CapeDepth.lean
