#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://applications.emro.who.int/imemrf/336/Med-J-Cairo-Univ-2020-88-3-1143-1156-eng.pdf' -o "$work/table.pdf"
run_python(){
  uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.16.3 python -B "$@"
}
run_python sinuswall.py "$work/table.pdf" > "$work/report"
diff -u sinuswall.txt "$work/report"
run_python -m unittest test_sinuswall
lean +leanprover/lean4:v4.36.0 SinusWall.lean
