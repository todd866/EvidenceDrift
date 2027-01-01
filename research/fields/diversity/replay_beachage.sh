#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC7892420.1/PMC7892420.1.txt -o "$work/alb.txt"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC7892420.1/rspb20202469supp1.docx -o "$work/alb.docx"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python beachage.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u beachage.txt "$work/report"
cmp beachage.png "$work/chart.png"
run_python -m unittest test_beachage
lean +leanprover/lean4:v4.36.0 BeachAge.lean
