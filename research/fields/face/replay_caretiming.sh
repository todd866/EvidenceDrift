#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export CARE_XML="$work/source.xml"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC6271564.1/PMC6271564.1.xml -o "$CARE_XML"
(cd "$work"; echo 'e4a200c7588244e90cd531d1ef7617ba47c8561e0169ce0701e791f72463854e  source.xml'|sha256sum -c -)
python3 -B caretiming.py "$CARE_XML" "$work/chart.svg" > "$work/report"
diff -u caretiming.txt "$work/report"
cmp caretiming.svg "$work/chart.svg"
python3 -B -m unittest test_caretiming
lean +leanprover/lean4:v4.36.0 CareTiming.lean
