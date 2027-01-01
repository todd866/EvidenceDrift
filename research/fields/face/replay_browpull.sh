#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC4975005.1
for n in 1 3 5; do
    curl -qfsSL --retry 3 "$base/peerj-04-2242-s00$n.docx" -o "$work/s$n"
done
curl -qfsSL --retry 3 "$base/peerj-04-2242-s015.eps" -o "$work/s15"
python3 -B browpull.py "$work" > "$work/result"
diff -u browpull.txt "$work/result"
BROWPULL_DATA="$work" python3 -B -m unittest test_browpull
lean +leanprover/lean4:v4.36.0 BrowPull.lean
