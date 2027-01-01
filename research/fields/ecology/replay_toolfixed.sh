#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://journals.plos.org/plosone/article'
curl -fsSL --retry 3 "$base/file?id=10.1371/journal.pone.0007416&type=manuscript" -o "$work/article"
curl -fsSL --retry 3 "$base/figure/image?download&size=large&id=10.1371/annotation/80db4649-46c1-40af-851b-f01968eec5d7.t002.cn" -o "$work/table.png"
python3 -B toolfixed.py "$work/article" "$work/table.png" > "$work/report"
diff -u toolfixed.txt "$work/report"
python3 -B -m unittest test_toolfixed
lean +leanprover/lean4:v4.36.0 ToolFixed.lean
