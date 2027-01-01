#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com'
curl -qfsSL --retry 3 "$base/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf" -o "$work/sk2.pdf"
curl -qfsSL --retry 3 "$base/PMC12776260.2/media-1.xlsx" -o "$work/media-1.xlsx"
run_python(){
  uv run --python 3.13 --with openpyxl==3.1.5 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_python orbitvault.py "$work" > "$work/report"
diff -u orbitvault.txt "$work/report"
export ORBITVAULT_INPUT="$work"
run_python -m unittest test_orbitvault
lean +leanprover/lean4:v4.36.0 OrbitVault.lean
