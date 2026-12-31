#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export ROOTS_CSV="$tmp/counts.csv"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC4768670.1/peerj-04-1679-s002.csv -o "$ROOTS_CSV"
python3 -B roots.py "$ROOTS_CSV" > "$tmp/result"
diff -u roots.txt "$tmp/result"
python3 -B -m unittest test_roots
lean +leanprover/lean4:v4.36.0 Roots.lean
