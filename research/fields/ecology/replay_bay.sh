#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${BAY_PDF:-}" ]; then
    BAY_PDF=$work/bay.pdf
    curl -fsSL --retry 2 https://open.uct.ac.za/server/api/core/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/content -o "$BAY_PDF"
fi
export BAY_PDF
run_bay_python() {
    uv run --python 3.13 --with pymupdf==1.28.2 python "$@"
}
run_bay_python bay.py "$BAY_PDF" > "$work/result"
diff -u bay.txt "$work/result"
run_bay_python -m unittest test_bay
lean +leanprover/lean4:v4.36.0 Bay.lean
