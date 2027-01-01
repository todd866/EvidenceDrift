#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export TABLE="$tmp/s.docx"
curl -qfsSL --retry 2 'https://static-content.springer.com/esm/art%3A10.1007%2Fs10329-021-00936-4/MediaObjects/10329_2021_936_MOESM1_ESM.docx' -o "$TABLE"
python3 -B -c 'import hashlib,sys
if hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest() != "d10084810ff3b46184df3cad1556aa1ea62c27cd9dc6f9bc9cc2b4918cc40108":
    sys.exit("Unexpected supplement hash")' "$TABLE"
python3 -B gruntchoice.py "$TABLE" > "$tmp/out"
diff -u gruntchoice.txt "$tmp/out"
python3 -B -m unittest test_gruntchoice
lean +leanprover/lean4:v4.36.0 GruntChoice.lean
