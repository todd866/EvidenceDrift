#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC10927518.1/pnas.2310545121
if [ -z "${BRITTANY_DATA:-}" ]; then
    BRITTANY_DATA=$work
    curl -fsSL --retry 2 "$base.sd01.xlsx" -o "$work/01.xlsx"
    curl -fsSL --retry 2 "$base.sapp.pdf" -o "$work/si.pdf"
fi
export BRITTANY_DATA
run_brittany_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python "$@"
}
run_brittany_python brittany.py "$BRITTANY_DATA" > "$work/result"
diff -u brittany.txt "$work/result"
run_brittany_python -m unittest test_brittany
lean +leanprover/lean4:v4.36.0 Brittany.lean
