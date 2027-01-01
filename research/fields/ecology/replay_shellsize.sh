#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0338785'
for i in 7 8; do
    curl -qfsSL --retry 3 "$base.s00$i&type=supplementary" -o "$work/s$i"
done
run_shell(){ uv run --python 3.13 --with openpyxl==3.1.5 --with scipy==1.17.1 --with numpy==2.4.3 python -B "$@"; }
run_shell shellsize.py "$work" > "$work/result"
diff -u shellsize.txt "$work/result"
run_shell -m unittest test_shellsize
lean +leanprover/lean4:v4.36.0 ShellSize.lean
