#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
run_milling_python() {
    uv run --python 3.13 --with scipy==1.18.1 python "$@"
}
run_milling_python milling.py > "$work/result"
diff -u milling.txt "$work/result"
run_milling_python -m unittest test_milling
lean +leanprover/lean4:v4.36.0 Milling.lean
