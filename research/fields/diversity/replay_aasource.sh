#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC5533724.1/PMC5533724.1.txt -o "$work/table"
export MPLBACKEND=Agg
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python aasource.py "$work/table" "$work/chart.png" > "$work/report"
diff -u aasource.txt "$work/report"
cmp aasource.png "$work/chart.png"
run_python -m unittest test_aasource
lean +leanprover/lean4:v4.36.0 AaSource.lean
