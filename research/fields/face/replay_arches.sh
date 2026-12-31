#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_arches_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python "$@"
}
run_arches_python arches.py "${1:-/tmp/bp3d.zip}" > "$work/result"
diff -u arches.txt "$work/result"
run_arches_python -m unittest test_arches test_transfer test_compliant
lean +leanprover/lean4:v4.36.0 Arches.lean
