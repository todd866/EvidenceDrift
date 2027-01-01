#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC4606157.1/PMC4606157.1.xml' -o "$work/article"
python3 -B sinusload.py "$work/article" > "$work/report"
diff -u sinusload.txt "$work/report"
SINUS_XML="$work/article" python3 -B -m unittest test_sinusload
lean +leanprover/lean4:v4.36.0 SinusLoad.lean
