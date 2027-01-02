#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://raw.githubusercontent.com
old=$base/ad-freiburg/anthropometric-measurements/9ce2612de9e63a11d67c3bd31bb46e77a10dd4a8
new=$base/AllenDowney/ProbablyOverthinkingIt/a964754cbcd548cc883cf01fe45a2c71bd97a8da/data
export SHAPE_ROOT="$work"
(
cd "$work"
for s in men women; do curl -qfsSL --retry 2 "$old/ansur_$s.txt" -o "$s.txt";done
for s in MALE FEMALE; do curl -qfsSL --retry 2 "$new/ANSURII${s}Public.csv" -o "$s.csv";done
sha256sum -c - <<'SUM'
ce0de2ff9c7d8ba7ed0cc779f18f102aa78a6b62ce4a3b06448c4001f22c055f  men.txt
38812965c4b634b076db82cf81d01f207023affa57af5418fd366510da368292  women.txt
ed7e800aa97a4d42f8286b988be2fe1883a2e789588169db959864b707d1757a  FEMALE.csv
0547aea0170e5293de519389981135e75803f02e6d40c77ace740decc0caac64  MALE.csv
SUM
)
uv run --with numpy==2.6.0 python -B adultshape.py "$work" > "$work/report"
diff -u adultshape.txt "$work/report"
uv run --with numpy==2.6.0 python -B -m unittest test_adultshape
lean +leanprover/lean4:v4.36.0 AdultShape.lean
