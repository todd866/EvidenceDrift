#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -qfsSL --retry 2 'https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf' -o "$tmp/book"
run_python() { uv run --python 3.13 --with pymupdf==1.26.5 python -B "$@"; }
run_python caveuse.py "$tmp/book" > "$tmp/counts"
diff -u caveuse.txt "$tmp/counts"
run_python -m unittest test_caveuse
lean +leanprover/lean4:v4.36.0 CaveUse.lean
