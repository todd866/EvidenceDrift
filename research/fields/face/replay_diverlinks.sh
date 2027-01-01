#!/bin/sh
set -eu
cd "$(dirname "$0")"
run_python() { uv run --python 3.13 --with numpy==2.4.3 python -B "$@"; }
lean +leanprover/lean4:v4.36.0 DiverLinks.lean
run_python -m unittest test_diverlinks
out=$(mktemp)
trap 'rm -f "$out"' EXIT
run_python diverlinks.py > "$out"
diff -u diverlinks.txt "$out"
