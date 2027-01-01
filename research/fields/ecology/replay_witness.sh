#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export SOURCE_PDF="$tmp/article.pdf"
curl -qfsSL --retry 2 https://www2.gwu.edu/~newsctr/newscenter/research/subiaul/subiaulpaper.pdf > "$SOURCE_PDF"
python3 -c 'import hashlib,sys
if hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest() != "f5e2ec0e2f8c35a57fc9a38c5081aeec6db834d6ec6ab019531eac724305b42b":
    sys.exit("Unexpected source hash")' "$SOURCE_PDF"
uv run --with pymupdf==1.28.2 python -B witness.py "$SOURCE_PDF" > "$tmp/report"
diff -u witness.txt "$tmp/report"
uv run --with pymupdf==1.28.2 python -B -m unittest test_witness
lean +leanprover/lean4:v4.36.0 Witness.lean
