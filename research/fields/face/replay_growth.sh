#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com/PMC12803535.1
(
 cd "$work"
 curl -qfsSL --retry 2 "$base/PMC12803535.1.xml" -o grow.xml
 curl -qfsSL --retry 2 "$base/AR-309-271-s002.docx" -o detail.docx
 curl -qfsSL --retry 2 "$base/AR-309-271-g002.jpg" -o fig.jpg
 sha256sum -c <<'HASH'
25695da3a384fdf5fa7ad545713679ed05b3e27dbd0ba4d8284eb75a0dc1e525  fig.jpg
8e964b20bde69bc0f04eece4fff83e86cf626b93b552d42607f2a926b5e1653d  grow.xml
38596d9d6d06382596ec5247dd573941c084e074482abe01832be640f03aa891  detail.docx
HASH
)
python3 growth.py "$work" > "$work/result"
diff -u growth.txt "$work/result"
python3 -m unittest test_growth
lean +leanprover/lean4:v4.36.0 Growth.lean
