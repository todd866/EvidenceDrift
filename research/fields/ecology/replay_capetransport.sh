#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -B capetransport.py > "$work/report"
diff -u capetransport.txt "$work/report"
python3 -B -m unittest test_capetransport
lean +leanprover/lean4:v4.36.0 CapeTransport.lean
