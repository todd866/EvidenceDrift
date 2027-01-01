#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11903302.1/41586_2024_8516_MOESM4_ESM.xlsx' -o "$work/table.xlsx"
run_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 --with scipy==1.18.1 --with numpy==2.6.0 python -B "$@"
}
run_python arcticages.py "$work/table.xlsx" > "$work/report"
diff -u arcticages.txt "$work/report"
run_python -m unittest test_arcticages
lean +leanprover/lean4:v4.36.0 ArcticAges.lean
