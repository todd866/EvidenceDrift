#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf -o "$work/table"
curl -qfsSL --retry 2 https://www.intcal.org/curves/intcal20.14c -o "$work/intcal20"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with pymupdf==1.28.2 python -B "$@"
}
run_python ustdate.py "$work/table" "$work/intcal20" > "$work/report"
diff -u ustdate.txt "$work/report"
run_python -m unittest test_ustdate test_negev
lean +leanprover/lean4:v4.36.0 UstDate.lean
