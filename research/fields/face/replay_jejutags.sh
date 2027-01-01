#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://rest.ensembl.org
for marker in rs66930627 rs10917724 rs67618914; do
    dest=$marker
    if [ "$marker" = rs66930627 ];then dest=var;else
        curl -qfsSL --max-time 90 --retry 3 "$base/ld/human/pairwise/rs66930627/$marker?content-type=application/json" -o "$work/$marker.ld"
    fi
    curl -qfsSL --max-time 90 --retry 3 "$base/variation/homo_sapiens/$marker?pops=1;content-type=application/json" -o "$work/$dest"
done
python3 -B jejutags.py "$work" > "$work/result"
diff -u jejutags.txt "$work/result"
python3 -B -m unittest test_jejutags
lean +leanprover/lean4:v4.36.0 JejuTags.lean
