#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 'https://pmc-oa-opendata.s3.amazonaws.com/PMC9125760.1/PMC9125760.1.xml' -o "$work/nt106.xml"
(cd "$work"; echo '4de9c51fe21082bdf878613a080c2a7654b7830844f7e95e077e2b17c2f86f87  nt106.xml'|sha256sum -c -)
uv run --with scipy==1.18.1 python -B ratewidth.py "$work/nt106.xml" > "$work/report"
diff -u ratewidth.txt "$work/report"
uv run --with scipy==1.18.1 python -B -m unittest test_ratewidth
lean +leanprover/lean4:v4.36.0 RateWidth.lean
