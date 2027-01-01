#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for f in S3 S4; do
  curl -qfsSL --retry 3 "https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_Data_file_$f.txt" -o "$work/$f"
done
python3 -B campreach.py "$work" > "$work/report"
diff -u campreach.txt "$work/report"
python3 -B -m unittest test_campreach
lean +leanprover/lean4:v4.36.0 CampReach.lean
