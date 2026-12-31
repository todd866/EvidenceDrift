#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${WOODLAND_PDF:-}" ]; then
    WOODLAND_PDF=$work/si.pdf
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11009636.1/pnas.2320484121.sapp.pdf -o "$WOODLAND_PDF"
fi
export WOODLAND_PDF
run_woodland_python() {
    uv run --python 3.13 --with pymupdf==1.28.2 python "$@"
}
run_woodland_python woodland.py "$WOODLAND_PDF" > "$work/result"
diff -u woodland.txt "$work/result"
run_woodland_python -m unittest test_woodland
lean +leanprover/lean4:v4.36.0 Woodland.lean
