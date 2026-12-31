#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${MNASRA_BOOK:-}" ]; then
    MNASRA_BOOK=$work/s1.xlsx
    curl -fsSL --retry 2 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0338785.s007&type=supplementary' -o "$MNASRA_BOOK"
fi
export MNASRA_BOOK
run_mnasra_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 python "$@"
}
run_mnasra_python mnasra.py "$MNASRA_BOOK" > "$work/result"
diff -u mnasra.txt "$work/result"
run_mnasra_python -m unittest test_mnasra
lean +leanprover/lean4:v4.36.0 Mnasra.lean
