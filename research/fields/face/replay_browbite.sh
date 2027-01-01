#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC4975005.1
curl -qfsSL --retry 3 "$base/PMC4975005.1.xml" -o "$work/led"
for n in 3 4; do
    curl -qfsSL --retry 3 "$base/peerj-04-2242-s00$n.docx" -o "$work/s$n"
done
python3 -B browbite.py "$work" > "$work/result"
diff -u browbite.txt "$work/result"
python3 -B test_browbite.py "$work"
lean +leanprover/lean4:v4.36.0 BrowBite.lean
