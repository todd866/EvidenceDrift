#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export SHARING=${SHARING:-$work/s.pdf} OPENBLAS_NUM_THREADS=1
if [ ! -f "$SHARING" ]; then
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC8556419.1/41467_2021_26503_MOESM1_ESM.pdf -o "$work/s.pdf"
fi
echo "a9ba8b444afc331e76da3ade624295a7e8fd1dd3a416e2759d83050fec851f33  $SHARING" | sha256sum -c
run_voyages() {
    uv run --python 3.13 --with numpy==2.3.5 --with pymupdf==1.28.2 --with scipy==1.16.3 python "$@"
}
run_voyages voyages.py "$SHARING" > "$work/result"
diff -u voyages.txt "$work/result"
run_voyages -m unittest test_voyages
lean +leanprover/lean4:v4.36.0 Voyages.lean
