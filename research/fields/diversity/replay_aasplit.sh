#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC5533724.1/PMC5533724.1.txt -o "$work/table"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python aasplit.py "$work/table" > "$work/report"
diff -u aasplit.txt "$work/report"
run_python -m unittest test_aasplit test_aasource
lean +leanprover/lean4:v4.36.0 AaSplit.lean
