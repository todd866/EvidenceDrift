#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 --with pyamg==5.4.1 python -B "$@"
}
run_python browbounce.py > "$work/report"
diff -u browbounce.txt "$work/report"
run_python -m unittest test_browbounce
run_python check_browbounce.py
lean +leanprover/lean4:v4.36.0 BrowBounce.lean
