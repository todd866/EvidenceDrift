#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${GENOME_BOOK:-}" ]; then
    GENOME_BOOK=$work/data.xlsx
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx -o "$GENOME_BOOK"
fi
run_crest_python() {
    uv run --python 3.13 --with scipy==1.17.1 --with openpyxl==3.1.5 python "$@"
}
curl -qfsSL --retry 2 https://www.frontiersin.org/journals/dental-medicine/articles/10.3389/fdmed.2025.1546295/xml -o "$work/study.xml"
run_crest_python crest.py "$GENOME_BOOK" "$work/study.xml" > "$work/result"
diff -u crest.txt "$work/result"
run_crest_python -m unittest test_crest
lean +leanprover/lean4:v4.36.0 Crest.lean
