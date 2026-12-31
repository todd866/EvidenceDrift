#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for chart in hsUFx NBA8q roQaO; do
    curl -fsSL --retry 2 "https://datawrapper.dwcdn.net/$chart/1/dataset.csv" -o "$work/$chart"
done
python3 harbour.py "$work" > "$work/result"
diff -u harbour.txt "$work/result"
python3 -m unittest test_harbour
lean +leanprover/lean4:v4.36.0 Harbour.lean
