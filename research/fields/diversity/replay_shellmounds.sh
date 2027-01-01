#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-023-02114-9/MediaObjects/41559_2023_2114_MOESM'
curl -fsSL --retry 3 "${base}4_ESM.xlsx" -o "$work/direct.xlsx"
curl -fsSL --retry 3 "${base}7_ESM.xlsx" -o "$work/stats.xlsx"
uv run --with openpyxl==3.1.5 python -B shellmounds.py "$work" > "$work/result"
diff -u shellmounds.txt "$work/result"
uv run --with openpyxl==3.1.5 python -B -m unittest test_shellmounds
lean +leanprover/lean4:v4.36.0 Shellmounds.lean
