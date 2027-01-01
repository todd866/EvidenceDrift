#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
run_python(){
    uv run --python 3.11 --with numpy==1.26.4 --with matplotlib==3.10.3 --with msprime==1.3.3 --with tskit==0.6.4 python -B "$@"
}
run_python nileflow.py "$work" "$work/chart.png" > "$work/report"
diff -u nileflow.txt "$work/report"
run_python nileprecision.py "$work" > "$work/precision"
diff -u nileprecision.txt "$work/precision"
cmp nileflow.png "$work/chart.png"
run_python -m unittest test_nileflow
lean +leanprover/lean4:v4.36.0 NileFlow.lean
