#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM2_ESM.pdf' -o "$work/voy.pdf"
run_python(){
  uv run --python 3.13 --with pymupdf==1.26.5 python -B "$@"
}
run_python windweek.py "$work" > "$work/report"
diff -u windweek.txt "$work/report"
run_python -m unittest test_windweek
lean +leanprover/lean4:v4.36.0 WindWeek.lean
