#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export DISSERTATION="$work/source.pdf"
curl -fsSL --retry 2 'https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf' -o "$DISSERTATION"
run_python() { uv run --python 3.13 --with pymupdf==1.26.5 python -B "$@"; }
lean +leanprover/lean4:v4.36.0 BrowPeak.lean
run_python -m unittest test_browpeak
run_python browpeak.py "$DISSERTATION" > "$work/result"
diff -u browpeak.txt "$work/result"
