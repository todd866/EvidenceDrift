#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${REFUGE_DATA:-}" ]; then
    REFUGE_DATA=$work
    (cd "$work"
     seq 1981 2024 | xargs -P 3 -I YEAR curl -fsSL --retry 2 --max-time 90 https://data.chc.ucsb.edu/products/CHIRPS/v3.0/annual/africa/tifs/chirps-v3.0.YEAR.tif -o YEAR.tif)
fi
export REFUGE_DATA
run_refuge_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with rasterio==1.5.2 python "$@"
}
run_refuge_python refuge.py "$REFUGE_DATA" > "$work/result"
diff -u refuge.txt "$work/result"
run_refuge_python -m unittest test_refuge
lean +leanprover/lean4:v4.36.0 Refuge.lean
