#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://d-nb.info/1255645202/34 -o "$work/tor.pdf"
    curl -qfsSL --retry 2 https://intcal.org/curves/marine20.14c -o "$work/marine20.14c"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with pymupdf==1.28.2 --with matplotlib==3.10.8 python -B "$@"
}
run_python wadiaghar.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u wadiaghar.txt "$work/report"
cmp wadiaghar.png "$work/chart.png"
run_python -m unittest test_wadiaghar
lean +leanprover/lean4:v4.36.0 WadiAghar.lean
