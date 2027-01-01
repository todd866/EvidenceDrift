#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for c in marine20 shcal20; do
  curl -fsSL --retry 3 "https://intcal.org/curves/$c.14c" -o "$work/$c.14c"
done
curl -fsSL --retry 3 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM1_ESM.xlsx' -o "$work/pots.xlsx"
run_python(){
  uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.3.5 python -B "$@"
}
run_python moundcounts.py "$work" > "$work/result"
diff -u moundcounts.txt "$work/result"
run_python -m unittest test_moundcounts
lean +leanprover/lean4:v4.36.0 MoundCounts.lean
