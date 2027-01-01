#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    pmc=https://pmc-oa-opendata.s3.amazonaws.com
    curl -qfsSL --retry 2 "$pmc/PMC4537386.1/NIHMS688129-supplement-1.pdf" -o "$work/fu.pdf"
    curl -qfsSL --retry 2 "$pmc/PMC8026394.2/PMC8026394.2.pdf" -o "$work/main.pdf"
    curl -qfsSL --retry 2 "$pmc/PMC9021735.1/evac045_supplementary_data.pdf" -o "$work/v22.pdf"
    curl -qfsSL --retry 2 https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.chrom.sizes -o "$work/hg19"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg MASK_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python bachomask.py "$MASK_DIR" "$work/chart.png" > "$work/report"
diff -u bachomask.txt "$work/report"
cmp bachomask.png "$work/chart.png"
run_python -m unittest test_bachomask
lean +leanprover/lean4:v4.36.0 BachoMask.lean
