#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python gulfphase.py "$work/chart.png" > "$work/report"
diff -u gulfphase.txt "$work/report"
cmp gulfphase.png "$work/chart.png"
run_python -m unittest test_gulfphase
lean +leanprover/lean4:v4.36.0 GulfPhase.lean
