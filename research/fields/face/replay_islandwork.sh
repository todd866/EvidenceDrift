#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com/PMC12129667.1'
curl -fsSL --retry 3 "$base/PMC12129667.1.xml" -o "$work/jej.xml"
curl -fsSL --retry 3 "$base/NIHMS2074498-supplement-1.pdf" -o "$work/jej.pdf"
run_python(){
  uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.17.1 python -B "$@"
}
run_python islandwork.py "$work" > "$work/result"
diff -u islandwork.txt "$work/result"
run_python -m unittest test_islandwork
lean +leanprover/lean4:v4.36.0 IslandWork.lean
