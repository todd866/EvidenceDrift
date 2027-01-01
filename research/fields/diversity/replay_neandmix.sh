#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export EARLY_FILE="${1:-$work/data.xlsx}" MPLBACKEND=Agg
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-2.xlsx" -o "$EARLY_FILE"
fi
run_python(){
    NUMBA_NUM_THREADS=5 uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.3.5 --with numba==0.63.1 python -B "$@"
}
run_python neandmix.py "$EARLY_FILE" > "$work/report"
diff -u neandmix.txt "$work/report"
run_python -m unittest test_neandmix
lean +leanprover/lean4:v4.36.0 NeandMix.lean
