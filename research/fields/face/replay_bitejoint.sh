#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com
curl -qfsSL --retry 3 "$base/PMC4975005.1/PMC4975005.1.xml" -o "$work/led"
curl -qfsSL --retry 3 "$base/PMC12014231.1/PMC12014231.1.xml" -o "$work/article"
python3 -B bitejoint.py "$work" > "$work/result"
diff -u bitejoint.txt "$work/result"
BITE_DATA="$work" python3 -B -m unittest test_bitejoint
lean +leanprover/lean4:v4.36.0 BiteJoint.lean
