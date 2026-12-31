#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1
run_margins_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -B "$@"
}
run_margins_python -m unittest test_margins test_curvature test_contactmap
run_margins_python margins.py "${1:-/tmp/bp3d.zip}" > "$tmp"
diff -u margins.txt "$tmp"
lean +leanprover/lean4:v4.36.0 Margins.lean
