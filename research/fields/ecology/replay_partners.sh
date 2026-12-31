#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://storage.googleapis.com/public.assets.arcticeider.com/education/edu_uploads/nunavut-wildlife-harvest-survey.pdf -o "$work/harvest.pdf"
(cd "$work"; echo '44a71be36563b12130681b72b7ccd81749610ec51048d6d228cf80e611aa5c29  harvest.pdf' | sha256sum -c -)
uv run --python 3.13 --with pymupdf==1.28.2 python partners.py "$work/harvest.pdf" > "$work/result"
diff -u partners.txt "$work/result"
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_partners
lean +leanprover/lean4:v4.36.0 Partners.lean
