#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC7343129.1/pone.0234924.s001.docx -o "$work/s.docx"
fi
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 WEAR_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python shellwear.py "$WEAR_DIR" "$work/chart.png" > "$work/report"
diff -u shellwear.txt "$work/report"
cmp shellwear.png "$work/chart.png"
run_python -m unittest test_shellwear
lean +leanprover/lean4:v4.36.0 ShellWear.lean
