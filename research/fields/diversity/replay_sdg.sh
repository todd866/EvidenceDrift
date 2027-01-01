#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/sdg"
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC7252617.1
for f in PMC7252617.1.txt pone.0232682.s005.txt; do
    curl -qfsSL --retry 2 "$base/$f" -o "$work/sdg/$f"
done
curl -qfsSL --retry 2 "$base/pone.0232682.s002.docx" -o "$work/sdg/s2"
curl -qfsSL --retry 2 https://www.intcal.org/curves/intcal13.14c -o "$work/sdg/intcal13"
curl -qfsSL --retry 2 https://www.intcal.org/curves/intcal20.14c -o "$work/intcal20"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 python -B "$@"
}
run_python sdg.py "$work/sdg" > "$work/report"
diff -u sdg.txt "$work/report"
run_python -m unittest test_sdg test_negev
lean +leanprover/lean4:v4.36.0 Sdg.lean
