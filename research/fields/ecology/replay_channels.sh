#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 2 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-17656-w/MediaObjects/41467_2020_17656_MOESM6_ESM.xlsx' -o "$work/data.xlsx"
run_channels_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 python "$@"
}
run_channels_python channels.py "$work/data.xlsx" > "$work/result"
diff -u channels.txt "$work/result"
run_channels_python -m unittest test_channels
lean +leanprover/lean4:v4.36.0 Channels.lean
