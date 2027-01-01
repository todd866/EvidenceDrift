#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://raw.githubusercontent.com/priyamoorjani/Neanderthal_dating/2ad9e49c051091fe6c1a977294aa2500cdb354a2/examples/ascertainment0_Hinch_Smap.snp -o "$work/a0"
curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf -o "$work/table"
c++ -O3 -shared -fPIC ustsites.cpp -o "$work/cov.so"
export SITE_LIB="$work/cov.so"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with pymupdf==1.28.2 python -B "$@"
}
run_python ustshape.py "$work/a0" "$SITE_LIB" "$work/table" > "$work/report"
diff -u ustshape.txt "$work/report"
run_python plot_ustshape.py "$work/report" > "$work/figure"
diff -u ustshape.svg "$work/figure"
run_python -m unittest test_ustshape test_ustjoint test_ustsites test_ustspan test_ustplot
lean +leanprover/lean4:v4.36.0 UstShape.lean
