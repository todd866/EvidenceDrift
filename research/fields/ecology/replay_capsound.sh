#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export GRAPH="$tmp/figure.jpg"
curl -qfsSL --retry 2 'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/613c/3746121/2833f6e8a14a/ajp0075-0715-f2.jpg' > "$GRAPH"
python3 -B -c 'import hashlib,sys
if hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest() != "e7a7695ccf24fbe6f7ec7cb8ec77ce6728452f59a67b215502b578b0242dc26a":
    sys.exit("Unexpected image hash")' "$GRAPH"
python3 -B capsound.py > "$tmp/report"
diff -u capsound.txt "$tmp/report"
uv run --with pillow==13.0.0 python -B -m unittest test_capsound
lean +leanprover/lean4:v4.36.0 CapSound.lean
