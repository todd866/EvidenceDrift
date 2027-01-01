#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://ars.els-cdn.com/content/image/1-s2.0-S0277379125004408-mmc1.xlsx -o "$work/deer80.xlsx"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python carmel.py "${1:-$work}" "$work/chart.png" > "$work/report"
diff -u carmel.txt "$work/report"
cmp carmel.png "$work/chart.png"
run_python -m unittest test_carmel
lean +leanprover/lean4:v4.36.0 Carmel.lean
