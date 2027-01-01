#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com'
for id in 4063697 4138988
do
  curl -fsSL --retry 3 "$base/PMC$id.1/PMC$id.1.txt" -o "$work/$id"
done
for n in 16 24
do
  curl -fsSL --retry 3 "$base/PMC4063697.1/pgen.1004423.s0$n.docx" -o "$work/$n"
done
python3 -B skullshare.py "$work" > "$work/out"
diff -u skullshare.txt "$work/out"
python3 -B -m unittest test_skullshare
lean +leanprover/lean4:v4.36.0 SkullShare.lean
