#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0007416&type=manuscript' -o "$work/source"
python3 -B toolrank.py "$work/source" > "$work/report"
diff -u toolrank.txt "$work/report"
python3 -B -m unittest test_toolrank
lean +leanprover/lean4:v4.36.0 ToolRank.lean
