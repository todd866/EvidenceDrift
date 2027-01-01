#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "$base/PMC11985351.1.pdf" -o "$work/cmain"
    curl -qfsSL --retry 2 "$base/41588_2025_2117_MOESM1_ESM.pdf" -o "$work/csup"
fi
export COBRAA_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with pymupdf==1.28.2 python -B "$@"
}
run_python cobraafit.py "$COBRAA_DIR" > "$work/report"
diff -u cobraafit.txt "$work/report"
run_python -m unittest test_cobraafit
lean +leanprover/lean4:v4.36.0 CobraaFit.lean
