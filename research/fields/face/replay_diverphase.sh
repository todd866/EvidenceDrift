#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 https://nielsen-lab.github.io/pdfs/papers/nomads.pdf -o "$work/paper"
run_phase(){
    uv run --python 3.13 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_phase diverphase.py "$work/paper" > "$work/result"
diff -u diverphase.txt "$work/result"
run_phase -m unittest test_diverphase
lean +leanprover/lean4:v4.36.0 DiverPhase.lean
