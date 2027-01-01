#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12885488.1/NIHMS2126551-supplement-Supplementary_Material_Figures_Tables.pdf -o "$work/li.pdf"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf -o "$work/aba8940_SM.pdf"
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_06m_p.grd -o "$work/earth68.grd"
    curl -qfsSL --retry 2 "https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-026-10625-1/MediaObjects/41586_2026_10625_MOESM10_ESM.xlsx" -o "$work/gn81.xlsx"
    file=pnas.2534576123.sapp.pdf
    curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/$file" -o "$work/$file"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python contactreach.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u contactreach.txt "$work/report"
cmp contactreach.png "$work/chart.png"
run_python alathar.py "$HUB_DIR" "$work/tracks.png" > "$work/tracks"
diff -u alathar.txt "$work/tracks"
cmp alathar.png "$work/tracks.png"
run_python -m unittest test_contactreach
lean +leanprover/lean4:v4.36.0 ContactReach.lean
