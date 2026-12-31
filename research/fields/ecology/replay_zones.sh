#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export SUP=${SUP:-$work/s.pdf}
if [ ! -f "$SUP" ]; then
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC8478944.1/mmc1.pdf -o "$work/s.pdf"
fi
echo "c268999ca7d31b593c854f1194f4d185bb369fe82bb2bb186277f13bfc276fe8  $SUP" | sha256sum -c
run_zones() {
    uv run --python 3.13 --with numpy==2.3.5 --with pymupdf==1.28.2 python "$@"
}
run_zones zones.py "$SUP" > "$work/result"
diff -u zones.txt "$work/result"
run_zones -m unittest test_zones
lean +leanprover/lean4:v4.36.0 Zones.lean
