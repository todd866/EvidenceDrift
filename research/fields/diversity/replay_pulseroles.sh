#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd03.xlsx' -o "$work/s3.xlsx"
curl -qfsSL --retry 3 https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd04.xlsx -o "$work/s4.xlsx"
export PULSE_INPUT="$work/s4.xlsx"
export DATES_INPUT="$work/s3.xlsx"
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.6.0 python -B "$@"
}
run_python pulseroles.py "$PULSE_INPUT" "$DATES_INPUT" > "$work/report"
diff -u pulseroles.txt "$work/report"
run_python -m unittest test_pulseroles
lean +leanprover/lean4:v4.36.0 PulseRoles.lean
