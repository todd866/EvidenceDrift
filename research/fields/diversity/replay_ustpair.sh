#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf -o "$work/table"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with pymupdf==1.28.2 python -B "$@"
}
run_python ustpair.py "$work/table" > "$work/report"
diff -u ustpair.txt "$work/report"
run_python -m unittest test_ustpair test_ustdate
lean +leanprover/lean4:v4.36.0 UstPair.lean
