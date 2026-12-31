#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1
if [ -z "${MATJES:-}" ]; then
    MATJES="$work"
    curl -qfsSL --retry 2 "$base/PMC12872451.1.xml" -o "$work/main.xml"
    curl -qfsSL --retry 2 "$base/41586_2025_9811_Tab1_ESM.jpg" -o "$work/table.jpg"
    curl -qfsSL --retry 2 "$base/41586_2025_9811_MOESM3_ESM.xlsx" -o "$work/book.xlsx"
fi
export MATJES OPENBLAS_NUM_THREADS=1
run_maternal(){
    uv run --python 3.13 --with numpy==2.4.3 --with openpyxl==3.1.5 python "$@"
}
run_maternal maternal.py "$MATJES" > "$work/result"
diff -u maternal.txt "$work/result"
run_maternal -m unittest test_maternal
lean +leanprover/lean4:v4.36.0 Maternal.lean
