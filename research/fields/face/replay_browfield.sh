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
export OMP_NUM_THREADS=${WIDE_THREADS:-6}
export WIDE_LIB="$work/step.so" WIDE_COUNTS="$work/counts.npy"
export FIELD_ROOT="$work"
g++ -std=c++17 -O3 -fopenmp -fPIC -shared -ffp-contract=off widestep.cpp fieldpeak.cpp -o "$WIDE_LIB"
run_python -m unittest test_browfield.Sensor
run_python browfield.py "$WIDE_LIB" "$source_path" "$work" > "$work/report"
diff -u browfield.txt "$work/report"
for f in fieldcompare fieldcontact fieldtail fieldrear fieldrange; do
    run_python "$f.py" "$work" > "$work/$f.txt"
    diff -u "$f.txt" "$work/$f.txt"
done
run_python fieldplot.py "$work" > "$work/plot"
diff -u fieldplot.svg "$work/plot"
run_python -m unittest test_browfield test_browwide test_browproject
lean +leanprover/lean4:v4.36.0 BrowField.lean
