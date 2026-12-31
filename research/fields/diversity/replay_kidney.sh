#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${GENOME_BOOK:-}" ]; then
    GENOME_BOOK=$work/data.xlsx
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx -o "$GENOME_BOOK"
fi
run_kidney_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 python "$@"
}
run_kidney_python kidney.py "$GENOME_BOOK" > "$work/result"
diff -u kidney.txt "$work/result"
run_kidney_python -m unittest test_kidney
lean +leanprover/lean4:v4.36.0 Kidney.lean
