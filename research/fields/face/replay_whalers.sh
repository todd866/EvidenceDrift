#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC13189349.1
curl -qfsSL --retry 2 "$base/pone.0347033.s002.xlsx" -o "$work/bones.xlsx"
(cd "$work"; echo '455f7881da552b4c21ab0d87158ee1ce0e69454c35d122495676773490127c8a  bones.xlsx' | sha256sum -c -)
uv run --python 3.13 --with openpyxl==3.1.5 python whalers.py "$work/bones.xlsx" > "$work/result"
diff -u whalers.txt "$work/result"
uv run --python 3.13 --with openpyxl==3.1.5 python -m unittest test_whalers
lean +leanprover/lean4:v4.36.0 Whalers.lean
