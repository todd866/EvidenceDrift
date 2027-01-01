#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4ff3/3295314/c0b2aab630a2/pnas.1108517109fig02.jpg' -o "$work/fig.jpg"
run_python(){
    uv run --python 3.13 --with pillow==11.3.0 python -B "$@"
}
run_python toolview.py "$work/fig.jpg" > "$work/report"
diff -u toolview.txt "$work/report"
run_python -m unittest test_toolview
lean +leanprover/lean4:v4.36.0 ToolView.lean
