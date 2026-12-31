#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1
run_curvature_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -B "$@"
}
run_curvature_python -m unittest test_curvature test_contactmap test_transfer
run_curvature_python curvature.py "${1:-/tmp/bp3d.zip}" > "$tmp"
diff -u curvature.txt "$tmp"
lean +leanprover/lean4:v4.36.0 Curvature.lean
