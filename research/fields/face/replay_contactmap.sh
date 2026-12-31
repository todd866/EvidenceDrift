#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1
run_contactmap_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -B "$@"
}
run_contactmap_python -m unittest test_contactmap test_compliant test_transfer
run_contactmap_python contactmap.py "${1:-/tmp/bp3d.zip}" > "$tmp"
diff -u contactmap.txt "$tmp"
lean +leanprover/lean4:v4.36.0 ContactMap.lean
