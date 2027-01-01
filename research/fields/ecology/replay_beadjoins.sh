#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0338785.s007&type=supplementary' -o "$work/s7"
run_wear(){
    uv run --python 3.13 --with openpyxl==3.1.5 python -B "$@"
}
run_wear beadjoins.py "$work/s7" > "$work/result"
diff -u beadjoins.txt "$work/result"
run_wear -m unittest test_beadjoins
lean +leanprover/lean4:v4.36.0 BeadJoins.lean
