#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export TABLE_XML="$work/source.xml"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC5386196.1/PMC5386196.1.xml -o "$TABLE_XML"
(cd "$work"; echo 'c38781f506f6512224e770610aa7326def9c3da13ddf34595ab67d6ec02f4627  source.xml'|sha256sum -c -)
python3 -B labelmap.py "$TABLE_XML" > "$work/report"
diff -u labelmap.txt "$work/report"
python3 -B -m unittest test_labelmap
lean +leanprover/lean4:v4.36.0 LabelMap.lean
