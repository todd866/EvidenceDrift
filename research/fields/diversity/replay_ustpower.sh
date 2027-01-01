#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://raw.githubusercontent.com/priyamoorjani/Neanderthal_dating/2ad9e49c051091fe6c1a977294aa2500cdb354a2/examples/ascertainment0_Hinch_Smap.snp -o "$work/a0"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf -o "$work/ranis"
curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2016_PNAS_Moorjani_BoneDating_0.pdf -o "$work/table"
c++ -O3 -shared -fPIC ustsites.cpp -o "$work/cov.so"
export SITE_LIB="$work/cov.so"
c++ -O3 -shared -fPIC ustem.cpp -o "$work/em.so"
export EM_LIB="$work/em.so"
export RANIS_TABLE="$work/ranis"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with pymupdf==1.28.2 python -B "$@"
}
run_python ustpower.py "$work/a0" "$SITE_LIB" "$work/table" "$work/ranis" "$EM_LIB" > "$work/report"
diff -u ustpower.txt "$work/report"
run_python -m unittest test_ustpower test_ustshape test_ustjoint test_ustsites test_ustspan test_ustplot
lean +leanprover/lean4:v4.36.0 UstPower.lean
