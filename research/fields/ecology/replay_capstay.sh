#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export SOURCE_PDF="$tmp/source.pdf"
curl -qfsSL --retry 2 'https://kar.kent.ac.uk/54728/1/Wheeler%202010%20IJP.pdf' > "$SOURCE_PDF"
python3 -B -c 'import hashlib,sys
if hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest() != "ecfed5f95650c437aee0c2eab82e3e1ae4360e26d68e3dcee587f088ee68b722":
    sys.exit("Unexpected source hash")' "$SOURCE_PDF"
python3 -B capstay.py > "$tmp/report"
diff -u capstay.txt "$tmp/report"
uv run --with pymupdf==1.28.2 python -B -m unittest test_capstay
lean +leanprover/lean4:v4.36.0 CapStay.lean
