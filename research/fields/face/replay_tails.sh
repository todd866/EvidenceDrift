#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1
run_tails_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python "$@"
}
run_tails_python tails.py "${1:-/tmp/bp3d.zip}" > "$work/result"
diff -u tails.txt "$work/result"
run_tails_python -m unittest test_tails test_arches test_transfer test_compliant
lean +leanprover/lean4:v4.36.0 Tails.lean
