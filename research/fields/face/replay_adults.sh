#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC12532765.1
(
 cd "$work"
 curl -qfsSL --retry 2 "$base/PMC12532765.1.xml" -o 12532765.xml
 curl -qfsSL --retry 2 "$base/414_2025_3568_MOESM1_ESM.docx" -o extra.docx
 sha256sum -c <<'HASH'
246ac382d24ba6e43e34a569d23f7910def4494b394c4e1c92aff140f50faf28  12532765.xml
d16c859bdcaf8a9bd7660c3228dca4c763ba67c3aeebc6ec5ae09022b4d339e6  extra.docx
HASH
)
python3 adults.py "$work" > "$work/result"
diff -u adults.txt "$work/result"
python3 -m unittest test_adults
lean +leanprover/lean4:v4.36.0 Adults.lean
