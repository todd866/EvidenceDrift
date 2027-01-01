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
fetch(){
 if [ -n "${FORDATA_GRID:-}" ]; then
   cp "$FORDATA_GRID/$1" "$work/$1"
 else
   curl -qfsSL --retry 3 --max-time 600 "$2" -o "$work/$1"
 fi
}
fetch sid https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_sid_gtif/ETOPO_2022_v1_15s_N00E120_surface_sid.tif
for y in 2022 2025; do
 fetch "t$y" "https://dap.ceda.ac.uk/bodc/gebco/global/gebco_$y/type_identifier_grid/geotiff/gebco_${y}_tid_n0.0_s-90.0_w90.0_e180.0.tif?download=1"
done
for x in 120 130; do
 fetch "g$x" "https://oceania.generic-mapping-tools.org/server/earth/earth_gebco/earth_gebco_15s_p/S10E$x.earth_gebco_15s_p.jp2"
done
run_grid bankcheck.py "$work" > "$work/result"
diff -u bankcheck.txt "$work/result"
run_grid -m unittest test_bankcheck test_fordata
lean +leanprover/lean4:v4.36.0 BankCheck.lean
