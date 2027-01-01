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
models=https://raw.githubusercontent.com/apragsdale/african-structure-paper/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models
grep 'merger_with_stem_migration' stem-inputs.tsv |while read -r path digest; do
    mkdir -p "$work/$(dirname "$path")"
    curl -qfsSL --retry 2 "$models/$path" -o "$work/$path"
done
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 --with pyyaml==6.0.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python test_capemerger.py
run_python capemerger.py "$work" "$work" "$work/chart.png" > "$work/report"
diff -u capemerger.txt "$work/report"
cmp capemerger.png "$work/chart.png"
lean +leanprover/lean4:v4.36.0 CapeMerger.lean
