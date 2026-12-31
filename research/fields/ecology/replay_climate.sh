#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(
 cd "$work"
 curl -qfsSL --retry 2 https://osf.io/download/g3x6w/ -o ages.csv
 curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11971293.1/41598_2025_95573_MOESM1_ESM.docx -o cl.docx
 curl -qfsSL --retry 2 https://osf.io/download/mb4gd/ -o analysis.R
 sha256sum -c <<'HASH'
9927f5c53931b9825c7831f2599d57b30e876d65db1cef3294361ca94ddb29c4  ages.csv
2a30ff00d0bd0cb7119a65616f53c3ab2531c32cb0e7aa0fc07d788f90e61f02  cl.docx
5ead56675babff6c73cb18de00ea6c72f58afba5b9a4b5266fe17acea49c7b5c  analysis.R
HASH
)
python3 climate.py "$work" > "$work/result"
diff -u climate.txt "$work/result"
python3 -m unittest test_climate
lean +leanprover/lean4:v4.36.0 Climate.lean
