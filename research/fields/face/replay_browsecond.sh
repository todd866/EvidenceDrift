#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run_python() {
    uv run --python 3.13 --with cvxopt==1.3.3 --with numpy==2.6.0 --with scipy==1.18.1 --with pyamg==5.4.1 python -B "$@"
}
if [ "$#" -gt 0 ]; then
    source_path=$1
else
    source_path=$work/halle.nrrd
    curl -qfsSL --retry 3 'https://zenodo.org/records/6108435/files/halle_skull_segmented.nrrd?download=1' -o "$source_path" ||
        curl -qfsSL --retry 3 'https://zenodo.org/api/records/6108435/files/halle_skull_segmented.nrrd/content' -o "$source_path"
fi
run_python browsecond.py "$source_path" > "$work/report"
diff -u browsecond.txt "$work/report"
run_python browcompare.py "$work/report" > "$work/compare"
diff -u browcompare.txt "$work/compare"
run_python browmatched.py "$source_path" > "$work/matched"
diff -u browmatched.txt "$work/matched"
run_python -m unittest test_browsecond test_browangle test_hallefront
lean +leanprover/lean4:v4.36.0 BrowSecond.lean
