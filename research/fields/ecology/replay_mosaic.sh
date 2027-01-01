#!/bin/sh
set -eu
cd "$(dirname "$0")"
atlas=${1:?pass the PHYLACINE_1.2 checkout path}
test "$(git -C "$atlas" rev-parse HEAD)" = 2fb87f0b994ee82daa6691931f15971535322a2e
git -C "$atlas" diff --exit-code HEAD -- Data/Traits Data/Ranges
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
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
run_ranges_python mosaic.py "$work" "$atlas" > "$work/result"
diff -u mosaic.txt "$work/result"
run_ranges_python -m unittest test_mosaic
lean +leanprover/lean4:v4.36.0 Mosaic.lean
