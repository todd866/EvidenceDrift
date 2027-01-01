#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC6126746.1/PMC6126746.1.txt' -o "$work/article"
python3 -B routepractice.py "$work/article" > "$work/report"
diff -u routepractice.txt "$work/report"
python3 -B -m unittest test_routepractice
lean +leanprover/lean4:v4.36.0 RoutePractice.lean
