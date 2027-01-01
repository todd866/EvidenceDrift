#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B boatmutual.py > "$tmp"
diff -u boatmutual.txt "$tmp"
python3 -B -m unittest test_boatmutual
lean +leanprover/lean4:v4.36.0 BoatMutual.lean
