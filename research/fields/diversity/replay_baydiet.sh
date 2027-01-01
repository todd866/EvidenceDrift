#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for n in 2 3; do
  curl -fsSL --retry 3 "https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM${n}_ESM.xlsx" -o "$work/diet$n.xlsx"
done
run_python(){
  uv run --python 3.13 --with openpyxl==3.1.5 --with scipy==1.17.1 python -B "$@"
}
run_python baydiet.py "$work" > "$work/result"
diff -u baydiet.txt "$work/result"
run_python -m unittest test_baydiet
lean +leanprover/lean4:v4.36.0 BayDiet.lean
