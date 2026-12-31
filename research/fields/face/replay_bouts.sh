#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -qfsSL --retry 2 https://www.gutenberg.org/cache/epub/62095/pg62095.txt -o "$tmp/cook"
python3 -B bouts.py "$tmp/cook" > "$tmp/result"
diff -u bouts.txt "$tmp/result"
python3 -B -m unittest test_bouts
lean +leanprover/lean4:v4.36.0 Bouts.lean
