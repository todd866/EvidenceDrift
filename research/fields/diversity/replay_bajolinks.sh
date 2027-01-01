#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC5567155.1/ejhg201788x2.pdf' -o "$work/table.pdf"
run_python(){
  uv run --python 3.13 --with pymupdf==1.26.5 python -B "$@"
}
run_python bajolinks.py "$work/table.pdf" > "$work/report"
diff -u bajolinks.txt "$work/report"
run_python -m unittest test_bajolinks
lean +leanprover/lean4:v4.36.0 BajoLinks.lean
