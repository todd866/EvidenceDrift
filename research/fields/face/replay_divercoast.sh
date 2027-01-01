#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean +leanprover/lean4:v4.36.0 DiverCoast.lean
python3 -B -m unittest test_divercoast
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B divercoast.py > "$out"
diff -u divercoast.txt "$out"
