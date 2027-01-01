#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with openpyxl==3.1.5 python -B "$@"
}
run_python landfall.py > "$work/landfall"
diff -u landfall.txt "$work/landfall"
run_python mothersahul.py > "$work/report"
diff -u mothersahul.txt "$work/report"
run_python -m unittest test_mothersahul
lean +leanprover/lean4:v4.36.0 MotherSahul.lean
