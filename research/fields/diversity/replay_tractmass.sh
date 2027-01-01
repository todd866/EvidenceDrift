#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10841429.319/PMC10841429.319.xml -o "$work/article"
curl -qfsSL --retry 2 https://raw.githubusercontent.com/TishkoffLab/Neanderthal_NHR_Manuscript/6c4183d9195dae6615c51453864919fcdec5ee91/SupplementalFile2_mle_estimator.py -o "$work/estimator"
run_python(){ uv run --python 3.13 python -B "$@"; }
run_python tractmass.py "$work" > "$work/report"
diff -u tractmass.txt "$work/report"
run_python -m unittest test_tractmass
lean +leanprover/lean4:v4.36.0 TractMass.lean
