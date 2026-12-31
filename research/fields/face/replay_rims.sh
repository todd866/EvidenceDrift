#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_rims_python() {
    uv run --python 3.13 --with numpy==2.4.3 python "$@"
}
run_rims_python rims.py > "$work/result"
diff -u rims.txt "$work/result"
run_rims_python -m unittest test_linked test_rims
lean +leanprover/lean4:v4.36.0 Rims.lean
