#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com
(
 cd "$work"
 curl -qfsSL --retry 2 "$base/PMC4398605.1/PMC4398605.1.xml" -o grip.xml
 curl -qfsSL --retry 2 "$base/PMC4061497.1/PMC4061497.1.xml" -o twin.xml
 sha256sum -c <<'HASH'
6e9d247a301ede54ee31a80a7269c75357010205404b7910709d38e39344aad3  grip.xml
8ffc1895a524a2768e3afdf84ae07e9ec1f7aad09bb795a8121af37e702516d3  twin.xml
HASH
)
python3 grip.py "$work" > "$work/result"
diff -u grip.txt "$work/result"
python3 -m unittest test_grip
lean +leanprover/lean4:v4.36.0 Grip.lean
