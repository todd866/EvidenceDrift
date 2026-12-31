#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1 PULSE="$tmp/recoil.so"
g++ -std=c++17 -Wall -Wextra -O3 -fPIC -shared recoil.cpp -o "$PULSE"
run_recoil_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -B "$@"
}
run_recoil_python -m unittest test_recoil test_contactmap test_compliant
run_recoil_python recoil.py "$PULSE" "${1:-/tmp/bp3d.zip}" > "$tmp/result"
diff -u recoil.txt "$tmp/result"
lean +leanprover/lean4:v4.36.0 Recoil.lean
