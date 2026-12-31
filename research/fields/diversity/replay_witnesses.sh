#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_witnesses_python() {
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 python "$@"
}
if [ -z "${WITNESS_BOOK:-}" ]; then
    WITNESS_BOOK=$work/oak.xlsx
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11541196.1/41559_2024_2532_MOESM2_ESM.xlsx -o "$WITNESS_BOOK"
fi
export WITNESS_BOOK
run_witnesses_python witnesses.py "$WITNESS_BOOK" > "$work/result"
diff -u witnesses.txt "$work/result"
run_witnesses_python -m unittest test_witnesses
lean +leanprover/lean4:v4.36.0 Witnesses.lean
