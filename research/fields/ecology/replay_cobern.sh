#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export COBERN="$work/source.xml"
curl -qfsSL --retry 2 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0157750&type=manuscript' -o "$COBERN"
python3 cobern.py "$COBERN" > "$work/result"
diff -u cobern.txt "$work/result"
python3 -m unittest test_cobern
lean +leanprover/lean4:v4.36.0 Cobern.lean
