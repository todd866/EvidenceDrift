#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-021-03863-y/MediaObjects/41586_2021_3863_MOESM1_ESM.pdf' -o "$work/kam.pdf"
printf '%s  %s\n' bbc5fe9d70705f63b6c55dc07e451314b6b1df4d220010d0b010782c7b359309 "$work/kam.pdf" | sha256sum -c -
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 python -B "$@"
}
run_python kamwater.py "$work/kam.pdf" > "$work/report"
diff -u kamwater.txt "$work/report"
run_python -m unittest test_kamwater
lean +leanprover/lean4:v4.36.0 KamWater.lean
