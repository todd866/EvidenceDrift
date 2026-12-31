#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${BAY_PDF:-}" ]; then
    BAY_PDF=$work/bay.pdf
    curl -fsSL --retry 2 https://open.uct.ac.za/server/api/core/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/content -o "$BAY_PDF"
fi
if [ -z "${GENOME_BOOK:-}" ]; then
    GENOME_BOOK=$work/data.xlsx
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx -o "$GENOME_BOOK"
fi
export BAY_PDF GENOME_BOOK
run_estates_python() {
    uv run --python 3.13 --with pymupdf==1.28.2 --with openpyxl==3.1.5 python "$@"
}
run_estates_python estates.py "$BAY_PDF" "$GENOME_BOOK" > "$work/result"
diff -u estates.txt "$work/result"
run_estates_python -m unittest test_estates
lean +leanprover/lean4:v4.36.0 Estates.lean
