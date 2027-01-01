#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://in-africa.org/wp-content/uploads/2012/12/Marean-2010-JHE-pinnacle-point-flora-shellfish-and-modern-human-origins.pdf' -o "$work/pp.pdf"
echo "0d4a8249e1d83e135d07f4983b238841af59d99c38b49bf81c317a3314f26927  $work/pp.pdf" | sha256sum -c -
run_python(){
  uv run --python 3.13 --with pymupdf==1.26.5 python -B "$@"
}
run_python cavefloor.py "$work/pp.pdf" > "$work/report"
diff -u cavefloor.txt "$work/report"
run_python -m unittest test_cavefloor
lean +leanprover/lean4:v4.36.0 CaveFloor.lean
