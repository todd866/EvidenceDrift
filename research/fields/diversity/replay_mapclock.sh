#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    for name in HapMapII DeCodeSexAveraged; do
        file=${name}_GRCh38.tar.gz
        curl -qfsSL --retry 2 "https://stdpopsim.s3.us-west-2.amazonaws.com/genetic_maps/HomSap/$file" -o "$work/$file"
    done
fi
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 python -B "$@"
}
run_python mapclock.py "${1:-$work}" > "$work/report"
diff -u mapclock.txt "$work/report"
run_python -m unittest test_mapclock
lean +leanprover/lean4:v4.36.0 MapClock.lean
