#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC11373871.1
export FLINT_DIR="${1:-$work}"
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "$base/PMC11373871.1.txt" -o "$work/flint60"
    curl -qfsSL --retry 2 "$base/pone.0307435.s015.docx" -o "$work/flint60.docx"
fi
python3 -B bachoflint.py "$FLINT_DIR" > "$work/report"
diff -u bachoflint.txt "$work/report"
python3 -B -m unittest test_bachoflint
lean +leanprover/lean4:v4.36.0 BachoFlint.lean
