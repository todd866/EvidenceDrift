#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1
if [ -z "${MATJES:-}" ]; then
    MATJES="$work"
    curl -qfsSL --retry 2 "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A48456C096942709BAB1A80C82F66E21/S0033822200056344a.pdf/approaches_to_estimating_marine_protein_in_human_collagen_for_radiocarbon_date_calibration.pdf" -o "$work/grave.pdf"
    curl -qfsSL --retry 2 "$base/PMC12872451.1.xml" -o "$work/main.xml"
    curl -qfsSL --retry 2 "$base/41586_2025_9811_Tab1_ESM.jpg" -o "$work/table.jpg"
    curl -qfsSL --retry 2 "$base/41586_2025_9811_MOESM3_ESM.xlsx" -o "$work/book.xlsx"
fi
export MATJES OPENBLAS_NUM_THREADS=1
run_forecast(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with numpy==2.4.3 --with openpyxl==3.1.5 python "$@"
}
run_forecast forecast.py "$MATJES" > "$work/result"
diff -u forecast.txt "$work/result"
run_forecast -m unittest test_maternal test_forecast
lean +leanprover/lean4:v4.36.0 Forecast.lean
