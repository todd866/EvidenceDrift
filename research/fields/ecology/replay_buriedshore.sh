#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC6561681.1
curl -qfsSL --retry 3 "$base/PMC6561681.1.xml" -o "$work/far.xml"
for name in s001.xlsx s002.docx;do
    curl -qfsSL --retry 3 "$base/pone.0217596.$name" -o "$work/$name"
done
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 python -B "$@"
}
export SHORE_INPUT="$work"
run_python buriedshore.py "$work" > "$work/report"
diff -u buriedshore.txt "$work/report"
run_python -m unittest test_buriedshore
lean +leanprover/lean4:v4.36.0 BuriedShore.lean
