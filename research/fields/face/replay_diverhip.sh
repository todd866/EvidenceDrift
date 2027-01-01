#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 "https://ksoem.or.kr/?jet_download=a1570428b69930f4273cbf893760787f627582f5" -o "$work/table.pdf"
echo "a76ac9b8eaf42044d6b8df856fe1e6f40c63675019583d30e460d8d52cd48f74  $work/table.pdf" | sha256sum -c -
uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.17.1 python -B diverhip.py "$work/table.pdf" > "$work/report"
diff -u diverhip.txt "$work/report"
lean +leanprover/lean4:v4.36.0 DiverHip.lean
