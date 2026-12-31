#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_aperture_python() {
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 python "$@"
}
run_aperture_python aperture.py > "$work/result"
diff -u aperture.txt "$work/result"
run_aperture_python -m unittest test_linked test_rims test_rimdepth test_aperture
lean +leanprover/lean4:v4.36.0 Aperture.lean
