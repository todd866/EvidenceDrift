#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${AZAPA_DIR:-}" ]; then
    AZAPA_DIR=$work
    base='https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0290690'
    curl -fsSL --retry 2 "$base.s001&type=supplementary" -o "$work/s1.xlsx"
    curl -fsSL --retry 2 "$base&type=manuscript" -o "$work/ata.xml"
    curl -fsSL --retry 2 'https://ieb-chile.cl/wp-content/uploads/2022/07/99.pdf' -o "$work/azapa.pdf"
fi
export AZAPA_DIR OPENBLAS_NUM_THREADS=1
run_azapa_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 --with scipy==1.17.1 --with numpy==2.4.3 --with pymupdf==1.28.2 python "$@"
}
run_azapa_python azapa.py "$AZAPA_DIR" > "$work/result"
diff -u azapa.txt "$work/result"
run_azapa_python -m unittest test_azapa
lean +leanprover/lean4:v4.36.0 Azapa.lean
