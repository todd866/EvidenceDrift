#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -B browdepth.py > "$work/report"
diff -u browdepth.txt "$work/report"
python3 -B -m unittest test_browdepth
lean +leanprover/lean4:v4.36.0 BrowDepth.lean
