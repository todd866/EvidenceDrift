#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export TAI_HTML="$tmp/article"
curl -qfsSL --retry 2 https://www.nature.com/articles/s42003-018-0142-3 > "$TAI_HTML"
python3 -B taishare.py > "$tmp/report"
diff -u taishare.txt "$tmp/report"
python3 -B -m unittest test_taishare
lean +leanprover/lean4:v4.36.0 TaiShare.lean
