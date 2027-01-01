#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
run_python(){
  uv run --python 3.13 --with numpy==2.4.3 --with openpyxl==3.1.5 --with pymupdf==1.26.5 python -B "$@"
}
export OPENBLAS_NUM_THREADS=1
run_python pairwindow.py > "$work/report"
diff -u pairwindow.txt "$work/report"
run_python -m unittest test_pairwindow
lean +leanprover/lean4:v4.36.0 PairWindow.lean
