#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B shellcarry.py > "$tmp/report"
diff -u shellcarry.txt "$tmp/report"
python3 -B -m unittest test_shellcarry
lean +leanprover/lean4:v4.36.0 ShellCarry.lean
