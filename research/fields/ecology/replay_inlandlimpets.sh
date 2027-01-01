#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
file=${1:-$work}/supp4
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-022-01667-5/MediaObjects/41559_2022_1667_MOESM4_ESM.xlsx' -o "$file"
fi
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 python -B "$@"
}
run_python inlandlimpets.py "$file" > "$work/report"
diff -u inlandlimpets.txt "$work/report"
run_python -m unittest test_inlandlimpets
lean +leanprover/lean4:v4.36.0 InlandLimpets.lean
