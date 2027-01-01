#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx -o "$work/hub.xlsx"
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_10m_p.grd -o "$work/earth.grd"
    curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2019_Science_NarasimhanPatterson_CentralSouthAsia_Supplement.pdf -o "$work/nar64.pdf"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 --with pymupdf==1.28.2 python -B "$@"
}
run_python huboasis.py "$HUB_DIR" > "$work/report"
diff -u huboasis.txt "$work/report"
run_python -m unittest test_huboasis
lean +leanprover/lean4:v4.36.0 HubOasis.lean
