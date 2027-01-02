#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 'https://pmc-oa-opendata.s3.amazonaws.com/PMC4841054.1/PMC4841054.1.xml' -o "$work/facial.xml"
(cd "$work"; echo 'b318d05d2a4902851b000e323db867c501eb719395f42623634658dc59f2098b  facial.xml'|sha256sum -c -)
python3 -B facetempo.py "$work/facial.xml" "$work/chart.svg" > "$work/report"
diff -u facetempo.txt "$work/report"
cmp facetempo.svg "$work/chart.svg"
python3 -B -m unittest test_facetempo
lean +leanprover/lean4:v4.36.0 FaceTempo.lean
