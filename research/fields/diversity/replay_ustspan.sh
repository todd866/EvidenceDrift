#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf -o "$work/table"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with pymupdf==1.28.2 python -B "$@"
}
run_python ustspan.py "$work/table" > "$work/report"
diff -u ustspan.txt "$work/report"
run_python -m unittest test_ustspan test_ustplot
lean +leanprover/lean4:v4.36.0 UstSpan.lean
