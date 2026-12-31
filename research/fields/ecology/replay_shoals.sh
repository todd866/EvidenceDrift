#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${REFUGE_DATA:-}" ]; then
    REFUGE_DATA=$work
    (cd "$work"
     seq 1981 2024 | xargs -P 3 -I YEAR curl -fsSL --retry 2 --max-time 90 https://data.chc.ucsb.edu/products/CHIRPS/v3.0/annual/africa/tifs/chirps-v3.0.YEAR.tif -o YEAR.tif)
fi
export REFUGE_DATA
if [ -z "${SHOALS_PDF:-}" ]; then
    SHOALS_PDF="$work/survey.pdf"
    curl -fsSL --retry 2 "https://sapfia.org.za/wp-content/uploads/2023/05/FISHERIES_2023_FEB_SWG-PEL_02-Final-survey-results.pdf" -o "$SHOALS_PDF"
fi
export SHOALS_PDF
run_shoals_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with rasterio==1.5.2 --with pymupdf==1.28.2 python "$@"
}
run_shoals_python shoals.py "$SHOALS_PDF" "$REFUGE_DATA" > "$work/result"
diff -u shoals.txt "$work/result"
run_shoals_python -m unittest test_shoals
lean +leanprover/lean4:v4.36.0 Shoals.lean
