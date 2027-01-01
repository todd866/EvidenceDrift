#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    file=pnas.2534576123.sapp.pdf
    curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/$file" -o "$work/$file"
fi
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 python -B "$@"
}
run_python neandties.py "${1:-$work}" > "$work/report"
diff -u neandties.txt "$work/report"
run_python -m unittest test_neandties
lean +leanprover/lean4:v4.36.0 NeandTies.lean
