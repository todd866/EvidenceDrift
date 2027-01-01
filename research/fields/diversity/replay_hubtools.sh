#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    base=https://pmc-oa-opendata.s3.amazonaws.com
    mkdir "$work/bk"
    curl -qfsSL --retry 2 "$base/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf" -o "$work/bk/bk.pdf"
    curl -qfsSL --retry 2 "$base/PMC9021735.1/evac045_supplementary_data.pdf" -o "$work/bk/v22.pdf"
    curl -qfsSL --retry 2 "$base/PMC9021735.1/PMC9021735.1.txt" -o "$work/bk/vallini"
    curl -qfsSL --retry 2 "$base/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx" -o "$work/hub.xlsx"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg TOOLS_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with openpyxl==3.1.5 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python hubtools.py "$TOOLS_DIR" "$work/chart.png" > "$work/report"
diff -u hubtools.txt "$work/report"
cmp hubtools.png "$work/chart.png"
run_python -m unittest test_hubtools
lean +leanprover/lean4:v4.36.0 HubTools.lean
