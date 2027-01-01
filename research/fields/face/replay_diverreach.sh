#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 https://nielsen-lab.github.io/pdfs/papers/nomads.pdf -o "$work/paper"
run_model(){
    uv run --python 3.13 --with numpy==2.4.3 --with pymupdf==1.26.5 python -B "$@"
}
run_model diverreach.py "$work/paper" > "$work/result"
diff -u diverreach.txt "$work/result"
run_model -m unittest test_diverreach
lean +leanprover/lean4:v4.36.0 DiverReach.lean
