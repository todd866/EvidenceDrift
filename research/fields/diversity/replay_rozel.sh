#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf -o "$work/aba8940_SM.pdf"
    curl -qfsSL --retry 2 https://journals.openedition.org/bmsap/pdf/7900 -o "$work/roz84.pdf"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12229643.1/PMC12229643.1.txt -o "$work/port84.txt"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python rozel.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u rozel.txt "$work/report"
cmp rozel.png "$work/chart.png"
run_python -m unittest test_rozel
lean +leanprover/lean4:v4.36.0 Rozel.lean
