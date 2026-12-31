#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_lineages_python() {
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 python "$@"
}
run_lineages_python lineages.py > "$work/result"
diff -u lineages.txt "$work/result"
run_lineages_python -m unittest test_lineages
lean +leanprover/lean4:v4.36.0 Lineages.lean
