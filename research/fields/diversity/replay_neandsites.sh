#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export EARLY_FILE="${1:-$work/data.xlsx}" MPLBACKEND=Agg
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-2.xlsx" -o "$EARLY_FILE"
fi
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.3.5 --with matplotlib==3.10.8 python -B "$@"
}
run_python neandsites.py "$EARLY_FILE" "$work/chart.png" > "$work/report"
diff -u neandsites.txt "$work/report"
cmp neandsites.png "$work/chart.png"
run_python -m unittest test_neandsites
lean +leanprover/lean4:v4.36.0 NeandSites.lean
