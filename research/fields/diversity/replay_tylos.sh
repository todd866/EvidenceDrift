#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    base=https://pmc-oa-opendata.s3.amazonaws.com/PMC10943591.1
    for i in 2 6 7 8; do
        curl -qfsSL --retry 2 "$base/mmc$i.xlsx" -o "$work/mmc$i.xlsx"
    done
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg TYLOS_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with openpyxl==3.1.5 --with matplotlib==3.10.8 python -B "$@"
}
run_python tylos.py "$TYLOS_DIR" "$work/chart.png" > "$work/report"
diff -u tylos.txt "$work/report"
cmp tylos.png "$work/chart.png"
run_python -m unittest test_tylos
lean +leanprover/lean4:v4.36.0 Tylos.lean
