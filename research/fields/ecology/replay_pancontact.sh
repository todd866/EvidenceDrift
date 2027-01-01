#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 3 https://dataverse.nl/api/access/datafile/552841 -o "$work/main.7z"
fi
run_python(){
    uv run --python 3.12 --with py7zr==1.0.0 --with openpyxl==3.1.5 python -B "$@"
}
run_python pancontact.py "${1:-$work/main.7z}" > "$work/report"
diff -u pancontact.txt "$work/report"
run_python -m unittest test_pancontact
lean +leanprover/lean4:v4.36.0 PanContact.lean
