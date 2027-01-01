#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    base=https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161
    curl -qfsSL --retry 2 "${base}_MOESM4_ESM.xlsx" -o "$work/hub.xlsx"
    curl -qfsSL --retry 2 "${base}_MOESM5_ESM.zip" -o "$work/hub66.zip"
    curl -qfsSL --retry 2 https://codeload.github.com/leovallini/ValliniHub2024/zip/refs/tags/v1.0.0 -o "$work/tag66.zip"
fi
export OPENBLAS_NUM_THREADS=1 HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with openpyxl==3.1.5 --with msprime==1.3.4 --with tskit==1.0.4 python -B "$@"
}
run_python hubsim.py "$HUB_DIR" > "$work/report"
diff -u hubsim.txt "$work/report"
run_python -m unittest test_hubsim
lean +leanprover/lean4:v4.36.0 HubSim.lean
