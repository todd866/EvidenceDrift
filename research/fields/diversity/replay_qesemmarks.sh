#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 --with pymupdf==1.28.2 python -B "$@"
}
pdf="$HUB_DIR/qesem98.pdf"
if [ ! -f "$pdf" ]; then
    pdf="$work/table.pdf"
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC6785254.1/aav9822_SM.pdf -o "$pdf"
fi
export QPDF="$pdf"
run_python qesemmarks.py "$work/chart.png" "$pdf" > "$work/report"
diff -u qesemmarks.txt "$work/report"
cmp qesemmarks.png "$work/chart.png"
run_python -m unittest test_qesemmarks
lean +leanprover/lean4:v4.36.0 QesemMarks.lean
