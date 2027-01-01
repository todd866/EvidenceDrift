#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://link.springer.com/chapter/10.1007/978-3-030-37367-2_3'
curl -fsSL --retry 3 "$base" -o "$work/splash"
curl -fsSL --retry 3 "$base/tables/2" -o "$work/tab2"
python3 -B drowned.py "$work" > "$work/report"
diff -u drowned.txt "$work/report"
python3 -B -m unittest test_drowned
lean +leanprover/lean4:v4.36.0 Drowned.lean
