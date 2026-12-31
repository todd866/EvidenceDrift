#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC4874031.1
(
 cd "$work"
 curl -qfsSL --retry 2 "$base/PMC4874031.1.xml" -o 4874031.xml
 curl -qfsSL --retry 2 "$base/ncomms11616-s1.pdf" -o old.pdf
 sha256sum -c <<'HASH'
cb5f15be3978700e53c1622e928f52699afee700414ad04504cabc91714dd49a  4874031.xml
4ddcba000424fbe629ed2b18e1906e0a012c581bf904690e4d0aab36f5a18267  old.pdf
HASH
)
uv run --python 3.13 --with pymupdf==1.28.2 python candela.py "$work" > "$work/result"
diff -u candela.txt "$work/result"
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_candela
lean +leanprover/lean4:v4.36.0 Candela.lean
