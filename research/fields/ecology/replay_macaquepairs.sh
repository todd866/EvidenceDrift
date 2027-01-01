#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC5775753.1
if [ "$#" -eq 0 ]; then
    for n in 13 14 15 17 18 19 21 22 23; do
        curl -qfsSL --retry 3 "$base/peerj-06-4271-s0$n.csv" -o "$work/b$n"
    done
fi
python3 -B macaquepairs.py "${1:-$work}" > "$work/report"
diff -u macaquepairs.txt "$work/report"
python3 -B -m unittest test_macaquepairs
lean +leanprover/lean4:v4.36.0 MacaquePairs.lean
