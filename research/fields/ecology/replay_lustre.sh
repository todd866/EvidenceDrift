#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0174051.s001&type=supplementary" -o "$work/methods"
echo "e79d59b71a988bfd47e2c3703e9442e52ca4cdde9ec1d45e30d4355695391169  $work/methods" | sha256sum -c -
for i in 4 5; do
  curl -fsSL --retry 3 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0174051.s00$i&type=supplementary" -o "$work/s$i.xlsx"
done
echo "f9da0be88c219f5ed2de311793abc3b386d34dcb524cc8be19ca0598536bfc6f  $work/s4.xlsx" | sha256sum -c -
echo "f64cb770b929120e6a649920f9a20be2569e3219b2d00ab71a354bbaed797c5c  $work/s5.xlsx" | sha256sum -c -
run_python(){
  uv run --python 3.13 --with openpyxl==3.1.5 python -B "$@"
}
run_python lustre.py "$work" > "$work/report"
diff -u lustre.txt "$work/report"
run_python -m unittest test_lustre
lean +leanprover/lean4:v4.36.0 Lustre.lean
