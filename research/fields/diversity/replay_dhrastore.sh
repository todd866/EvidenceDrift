#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 DHRACURVE="$work"
curl -qfsSL --retry 2 https://intcal.org/curves/intcal20.14c -o "$work/intcal20.14c"
(cd "$work"; echo '974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e  intcal20.14c'|sha256sum -c -)
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python dhrastore.py "$work" "$work/chart.png" > "$work/report"
diff -u dhrastore.txt "$work/report"
cmp dhrastore.png "$work/chart.png"
run_python -m unittest test_dhrastore
lean +leanprover/lean4:v4.36.0 DhraStore.lean
