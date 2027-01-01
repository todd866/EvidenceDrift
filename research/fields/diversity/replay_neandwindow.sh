#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for file in PMC13037865.1.txt pnas.2534576123.sapp.pdf; do
        curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/$file" -o "$work/$file"
    done
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python neandwindow.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u neandwindow.txt "$work/report"
cmp neandwindow.png "$work/chart.png"
run_python -m unittest test_neandwindow
lean +leanprover/lean4:v4.36.0 NeandWindow.lean
