#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export DISSERTATION="$work/source.pdf"
curl -fsSL --retry 2 'https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf' -o "$DISSERTATION"
run_python() { uv run --python 3.13 --with scipy==1.18.1 --with numpy==2.6.0 --with pymupdf==1.26.5 python -B "$@"; }
lean +leanprover/lean4:v4.36.0 BrowCurve.lean
run_python -m unittest test_browcurve
run_python browcurve.py "$DISSERTATION" > "$work/result"
diff -u browcurve.txt "$work/result"
