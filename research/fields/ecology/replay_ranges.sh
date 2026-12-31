#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tile=ETOPO_2022_v1_15s_N45W015_surface.tif
fetch_file(){
 if [ -n "${RANGES_DATA:-}" ]; then cp "$RANGES_DATA/$1" "$work/$1"
 else curl -qfsSL --retry 2 "$2/$1" -o "$work/$1"
 fi
 printf '%s  %s\n' "$3" "$work/$1" | sha256sum -c -
}
fetch_file "$tile" https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif 4accf0190b62f20c2adc1bf29bd4ee98ddd1be885745276f2476b0d941e0d195
fetch_file spratt2016.txt https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016 4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c
export OPENBLAS_NUM_THREADS=1
run_ranges_python(){
 uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python "$@"
}
fetch_source(){
 if [ -n "${RANGES_DATA:-}" ]; then cp "$RANGES_DATA/$1" "$work/$1"
 else curl -qfsSL --retry 2 "$2" -o "$work/$1"
 fi
 printf '%s  %s\n' "$3" "$work/$1" | sha256sum -c -
}
fetch_source ages.csv https://osf.io/download/g3x6w/ 9927f5c53931b9825c7831f2599d57b30e876d65db1cef3294361ca94ddb29c4
fetch_source biz.xml https://pmc-oa-opendata.s3.amazonaws.com/PMC8457661.1/PMC8457661.1.xml 1db197271c221fdbcbe38bb226a4db3cea3a73aac5c92fae67fa998c01870e76
run_ranges_python ranges.py "$work" > "$work/result"
diff -u ranges.txt "$work/result"
run_ranges_python -m unittest test_ranges
lean +leanprover/lean4:v4.36.0 Ranges.lean
