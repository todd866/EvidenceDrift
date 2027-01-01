#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python gulfstore.py "$work/chart.png" > "$work/report"
diff -u gulfstore.txt "$work/report"
cmp gulfstore.png "$work/chart.png"
run_python -m unittest test_gulfstore
lean +leanprover/lean4:v4.36.0 GulfStore.lean
pdf="$HUB_DIR/qesem98.pdf"
if [ ! -f "$pdf" ]; then
    pdf="$work/table.pdf"
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC6785254.1/aav9822_SM.pdf -o "$pdf"
fi
uv run --python 3.13 --with numpy==2.4.3 --with pypdf==6.5.0 python -B qesemstore.py "$pdf" > "$work/fit"
diff -u qesemstore.txt "$work/fit"
