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
fetch_temara ages.csv https://osf.io/download/g3x6w/ 9927f5c53931b9825c7831f2599d57b30e876d65db1cef3294361ca94ddb29c4
fetch_temara world20.tif https://esa-worldcover.s3.eu-central-1.amazonaws.com/v100/2020/map/ESA_WorldCover_10m_2020_v100_N33W009_Map.tif a7ad7b3956141c3f67ec7a7c466e45b6a62b28b2da0b904af5ac67f9dd5a9cd3
fetch_temara world.tif https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N33W009_Map.tif 69ae4b183296853c097eb7dc31d834e853b01f80f00c11568eeeb13d0a950864
run_python(){ uv run --python 3.13 --with basemap-data-hires==2.0.0 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 python -B "$@"; }
run_python shorewater.py "$work" > "$work/result"
diff -u shorewater.txt "$work/result"
run_python -m unittest test_shorewater
lean +leanprover/lean4:v4.36.0 ShoreWater.lean
