#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "$base/PMC11118355.1.pdf" -o "$work/iasi58.pdf"
    curl -qfsSL --retry 2 "$base/media-2.xlsx" -o "$work/iasimedia-2.xlsx"
fi
run_python(){
    NUMBA_NUM_THREADS=5 uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.3.5 --with numba==0.63.1 --with scipy==1.17.1 --with pymupdf==1.28.2 python -B "$@"
}
run_python neandtail.py "${1:-$work}" > "$work/report"
diff -u neandtail.txt "$work/report"
run_python -m unittest test_neandtail
lean +leanprover/lean4:v4.36.0 NeandTail.lean
