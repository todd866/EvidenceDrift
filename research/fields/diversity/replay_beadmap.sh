#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    base=https://static-content.springer.com/esm/art%3A10.1038%2Fs41562-023-01803-6/MediaObjects/41562_2023_1803_MOESM
    for i in 4 6 7; do curl -qfsSL --retry 2 "${base}${i}_ESM.xlsx" -o "$work/b76$i.xlsx"; done
fi
export HUB_DIR="${1:-$work}" OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 python -B "$@"
}
run_python beadmap.py "${1:-$work}" > "$work/report"
diff -u beadmap.txt "$work/report"
run_python -m unittest test_beadmap
lean +leanprover/lean4:v4.36.0 BeadMap.lean
