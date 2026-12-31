#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tile=ETOPO_2022_v1_15s_S30E015_surface.tif
fetch_cape(){
 if [ -n "${CAPE_DATA:-}" ]; then cp "$CAPE_DATA/$1" "$work/$1"
 else curl -qfsSL --retry 2 "$2/$1" -o "$work/$1"
 fi
 printf '%s  %s\n' "$3" "$work/$1" | sha256sum -c -
}
fetch_cape "$tile" https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif c94ed6b8e05de0fd33f3bce7f4d9a97b19d0f7ab00754fbca1fc1d82c4591f7b
fetch_cape spratt2016.txt https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016 4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c
export OPENBLAS_NUM_THREADS=1 CAPE_DATA="$work"
run_cape_python(){
 uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python "$@"
}
export DRAINAGE="$work/drainage"
g++ -std=c++17 -Wall -O3 drainage.cpp -o "$DRAINAGE"
run_cape_python reaches.py "$work" "$DRAINAGE" "$work/reaches.svg" > "$work/result"
diff -u reaches.txt "$work/result"
cmp reaches.svg "$work/reaches.svg"
run_cape_python -m unittest test_reaches
lean +leanprover/lean4:v4.36.0 Reaches.lean
