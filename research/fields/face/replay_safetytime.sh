#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com
export REVIEW="$work/review.xml" STUDY="$work/study.xml"
curl -qfsSL --retry 2 "$base/PMC7484378.1/PMC7484378.1.xml" -o "$REVIEW"
curl -qfsSL --retry 2 "$base/PMC4889152.1/PMC4889152.1.xml" -o "$STUDY"
(cd "$work"; sha256sum -c - <<'SUM'
58b81c77717995a4e19ce6bde89eec4769e630c89b4df19c05bf3dcb4574d85d  review.xml
607006f0f55ca910c26643a420a88e6c30cbd8a4a08bd9ccd29a58fc7c69af40  study.xml
SUM
)
python3 -B safetytime.py "$REVIEW" "$STUDY" > "$work/report"
diff -u safetytime.txt "$work/report"
python3 -B -m unittest test_safetytime
lean +leanprover/lean4:v4.36.0 SafetyTime.lean
