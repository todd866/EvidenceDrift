#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python surdud.py "$work/chart.png" > "$work/report"
diff -u surdud.txt "$work/report"
cmp surdud.png "$work/chart.png"
run_python -m unittest test_surdud
lean +leanprover/lean4:v4.36.0 Surdud.lean
