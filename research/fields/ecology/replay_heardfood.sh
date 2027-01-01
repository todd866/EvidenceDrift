#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
file=${1:-$work}/sound.pdf
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 'https://pure.mpg.de/rest/items/item_1554376/component/file_2227004/content' -o "$file"
fi
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 python -B "$@"
}
run_python heardfood.py "$file" > "$work/report"
diff -u heardfood.txt "$work/report"
run_python -m unittest test_heardfood
lean +leanprover/lean4:v4.36.0 HeardFood.lean
