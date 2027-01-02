#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export FACE_PDF="$work/p.pdf"
curl -qfsSL --retry 2 'https://journals.ur.edu.pl/ejcem/article/download/11671/10505' -o "$FACE_PDF"
(cd "$work"; echo '6dacfea35df2c2bb9fdb5614aee50a552c05170d1124e749e651b3d6e702aa9a  p.pdf'|sha256sum -c -)
uv run --with pymupdf==1.28.2 python -B facewaves.py "$FACE_PDF" "$work/chart.svg" > "$work/report"
diff -u facewaves.txt "$work/report"
cmp facewaves.svg "$work/chart.svg"
uv run --with pymupdf==1.28.2 python -B -m unittest test_facewaves
lean +leanprover/lean4:v4.36.0 FaceWaves.lean
