#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -B landingpact.py > "$work/report"
diff -u landingpact.txt "$work/report"
python3 -B -m unittest test_landingpact
lean +leanprover/lean4:v4.36.0 LandingPact.lean
