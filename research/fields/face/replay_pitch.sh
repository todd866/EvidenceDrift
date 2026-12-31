#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1 PULSE="$tmp/recoil.so"
g++ -std=c++17 -Wall -Wextra -O3 -fPIC -shared recoil.cpp -o "$PULSE"
run_pitch_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -B "$@"
}
run_pitch_python -m unittest test_pitch test_recoil test_contactmap
run_pitch_python pitch.py "$PULSE" "${1:-/tmp/bp3d.zip}" > "$tmp/result"
diff -u pitch.txt "$tmp/result"
lean +leanprover/lean4:v4.36.0 Pitch.lean
