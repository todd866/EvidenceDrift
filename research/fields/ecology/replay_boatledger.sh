#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B boatledger.py > "$tmp"
diff -u boatledger.txt "$tmp"
python3 -B -m unittest test_boatledger
lean +leanprover/lean4:v4.36.0 BoatLedger.lean
