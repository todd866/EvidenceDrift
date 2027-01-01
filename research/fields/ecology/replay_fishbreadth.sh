#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -gt 0 ]; then
    pdf=$1
else
    pdf=$work/source.pdf
    curl -qfsSL --retry 3 'https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf' -o "$pdf"
fi
run_python(){
    uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.18.1 --with numpy==2.6.0 python -B "$@"
}
run_python fishbreadth.py "$pdf" > "$work/report"
diff -u fishbreadth.txt "$work/report"
run_python -m unittest test_fishbreadth
lean +leanprover/lean4:v4.36.0 FishBreadth.lean
