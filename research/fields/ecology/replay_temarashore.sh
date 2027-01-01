#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
fetch_temara(){
 if [ -n "${TEMARA_DATA:-}" ]; then cp "$TEMARA_DATA/$1" "$work/$1"
 else curl -qfsSL --retry 2 "$2" -o "$work/$1"
 fi
 printf '%s  %s\n' "$3" "$work/$1" | sha256sum -c -
}
fetch_temara m.tif https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/ETOPO_2022_v1_15s_N45W015_surface.tif 4accf0190b62f20c2adc1bf29bd4ee98ddd1be885745276f2476b0d941e0d195
fetch_temara spratt2016.txt https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt 4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c
run_python(){ uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"; }
run_python temarashore.py "$work" > "$work/result"
diff -u temarashore.txt "$work/result"
run_python -m unittest test_temarashore
lean +leanprover/lean4:v4.36.0 TemaraShore.lean
