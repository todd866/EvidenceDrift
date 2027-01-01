#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://codeload.github.com/leovallini/ValliniHub2024/zip/refs/tags/v1.0.0 -o "$work/tag66.zip"
    curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf -o "$work/fus69.pdf"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx -o "$work/hub.xlsx"
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_10m_p.grd -o "$work/earth.grd"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 python -B "$@"
}
run_python hubadjust.py "$HUB_DIR" > "$work/report"
diff -u hubadjust.txt "$work/report"
run_python -m unittest test_hubadjust
lean +leanprover/lean4:v4.36.0 HubAdjust.lean
