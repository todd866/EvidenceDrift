#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export ARCHIVE="$tmp/archive.zip"
curl -qfsSL --retry 2 https://data.mendeley.com/public-api/zip/kf7ftjrrhx/download/3 -o "$ARCHIVE"
python3 -B digging.py "$ARCHIVE" > "$tmp/result"
diff -u digging.txt "$tmp/result"
python3 -B -m unittest test_digging
lean +leanprover/lean4:v4.36.0 Digging.lean
