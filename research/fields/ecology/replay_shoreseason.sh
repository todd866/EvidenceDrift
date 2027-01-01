#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with scipy==1.18.1 --with numpy==2.6.0 python -B "$@"
}
run_python shoreseason.py > "$work/report"
diff -u shoreseason.txt "$work/report"
run_python -m unittest test_shoreseason
lean +leanprover/lean4:v4.36.0 ShoreSeason.lean
