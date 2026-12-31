#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 2 https://volweb.utk.edu/~auerbach/Howell.csv -o "$work/how"
run_frontal_python() {
    uv run --python 3.13 --with numpy==2.6.0 python "$@"
}
run_frontal_python frontal.py "$work/how" > "$work/result"
diff -u frontal.txt "$work/result"
run_frontal_python -m unittest test_frontal
lean +leanprover/lean4:v4.36.0 Frontal.lean
