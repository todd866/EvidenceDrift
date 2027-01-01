#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export SOURCE_PDF="$tmp/source.pdf"
curl -qfsSL --retry 2 'https://bec.ucla.edu/wp-content/uploads/sites/108/archive/papers/AlvardPaper1.pdf' > "$SOURCE_PDF"
python3 -B -c 'import hashlib,sys
if hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest() != "bf139950861401a44d1020eaf5ac80f1e970a1b9f4d1485edc0308a7819ed29b":
    sys.exit("Unexpected source hash")' "$SOURCE_PDF"
python3 -B absentshare.py > "$tmp/report"
diff -u absentshare.txt "$tmp/report"
uv run --with pymupdf==1.28.2 python -B -m unittest test_absentshare
lean +leanprover/lean4:v4.36.0 AbsentShare.lean
