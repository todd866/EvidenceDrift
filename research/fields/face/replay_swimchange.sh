#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for id in 5764834 5819466
do
  curl -fsSL --retry 3 "https://pmc-oa-opendata.s3.amazonaws.com/PMC$id.1/PMC$id.1.txt" -o "$work/$id"
done
python3 -B swimchange.py "$work" > "$work/out"
diff -u swimchange.txt "$work/out"
python3 -B -m unittest test_swimchange
lean +leanprover/lean4:v4.36.0 SwimChange.lean
