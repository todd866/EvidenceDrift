#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${ARICA_BOOK:-}" ]; then
    ARICA_BOOK=$work/s1.xlsx
    curl -fsSL --retry 2 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0290690.s001&type=supplementary' -o "$ARICA_BOOK"
fi
export ARICA_BOOK OPENBLAS_NUM_THREADS=1
run_atacama_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 --with scipy==1.17.1 --with numpy==2.4.3 python "$@"
}
run_atacama_python atacama.py "$ARICA_BOOK" > "$work/result"
diff -u atacama.txt "$work/result"
run_atacama_python -m unittest test_atacama
lean +leanprover/lean4:v4.36.0 Atacama.lean
