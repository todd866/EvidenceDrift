#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12885488.1/NIHMS2126551-supplement-Supplementary_Material_Figures_Tables.pdf -o "$work/li.pdf"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python neandreturn.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u neandreturn.txt "$work/report"
cmp neandreturn.png "$work/chart.png"
run_python -m unittest test_neandreturn
lean +leanprover/lean4:v4.36.0 NeandReturn.lean
