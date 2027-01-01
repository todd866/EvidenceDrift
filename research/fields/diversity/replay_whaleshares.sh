#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" = 0 ]; then
    curl -qfsSL --retry 3 'https://www.adfg.alaska.gov/techpap/TP511.pdf' -o "$work/table.pdf"
    set -- "$work/table.pdf"
fi
run_python() {
    uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.18.1 --with numpy==2.6.0 python -B "$@"
}
run_python whaleshares.py "$1" > "$work/report"
diff -u whaleshares.txt "$work/report"
run_python -m unittest test_whaleshares
lean +leanprover/lean4:v4.36.0 WhaleShares.lean
