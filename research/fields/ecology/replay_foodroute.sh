#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
file=${1:-$work}/seesaw.docx
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-024-68159-3/MediaObjects/41598_2024_68159_MOESM1_ESM.docx' -o "$file"
fi
run_python(){
    uv run --no-project --python 3.13 python -B "$@"
}
run_python foodroute.py "$file" > "$work/report"
diff -u foodroute.txt "$work/report"
run_python -m unittest test_foodroute
lean +leanprover/lean4:v4.36.0 FoodRoute.lean
