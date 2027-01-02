#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export TABLE_XML="$work/source.xml"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC5386196.1/PMC5386196.1.xml -o "$TABLE_XML"
(cd "$work"; echo 'c38781f506f6512224e770610aa7326def9c3da13ddf34595ab67d6ec02f4627  source.xml'|sha256sum -c -)
python3 -B quartilemix.py "$TABLE_XML" > "$work/report"
diff -u quartilemix.txt "$work/report"
python3 -B -m unittest test_quartilemix
lean +leanprover/lean4:v4.36.0 QuartileMix.lean
