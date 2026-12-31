#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 quadrates.py > "$work/result"
diff -u quadrates.txt "$work/result"
python3 -m unittest test_quadrates
lean +leanprover/lean4:v4.36.0 Quadrates.lean
