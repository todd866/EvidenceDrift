#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1
export SAHUL_TABLE="$work/s2.pdf"
curl -qfsSL --retry 3 "$base/41598_2019_42946_MOESM2_ESM.pdf" -o "$SAHUL_TABLE"
run_python(){ uv run --python 3.13 --with pymupdf==1.26.5 python -B "$@"; }
run_python sahulcalendar.py "$SAHUL_TABLE" > "$work/report"
diff -u sahulcalendar.txt "$work/report"
run_python -m unittest test_sahulcalendar
lean +leanprover/lean4:v4.36.0 SahulCalendar.lean
