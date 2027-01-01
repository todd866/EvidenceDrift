#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
file=${1:-"$work/data.xlsx"}
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 3 https://osf.io/download/5ef2c0936598280273cf493b/ -o "$file"
fi
run_python(){
    uv run --python 3.12 --with openpyxl==3.1.5 python -B "$@"
}
run_python partnergain.py "$file" > "$work/report"
diff -u partnergain.txt "$work/report"
run_python -m unittest test_partnergain
lean +leanprover/lean4:v4.36.0 PartnerGain.lean
