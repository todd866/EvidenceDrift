#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://ars.els-cdn.com/content/image/1-s2.0-S0960982217311958-mmc4.xlsx -o "$work/yang744.xlsx"
    curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf -o "$work/fus69.pdf"
    base=https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM
    curl -qfsSL --retry 2 "${base}3_ESM.xlsx" -o "$work/post69.xlsx"
    curl -qfsSL --retry 2 "${base}4_ESM.xlsx" -o "$work/post744.xlsx"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with matplotlib==3.10.8 python -B "$@"
}
run_python goyet.py "${1:-$work}" "$work/chart.png" > "$work/report"
diff -u goyet.txt "$work/report"
cmp goyet.png "$work/chart.png"
run_python -m unittest test_goyet
lean +leanprover/lean4:v4.36.0 Goyet.lean
