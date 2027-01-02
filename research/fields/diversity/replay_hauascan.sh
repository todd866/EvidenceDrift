#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
if [ -f "${1:-$work}/haua.tar.gz" ]; then
    cp "$1/haua.tar.gz" "$work/"
else
    curl -qfsSL --retry 2 'https://codeload.github.com/Rosarniz/LIBS-imaging-Haua-Fteah/tar.gz/40f0ba4d5d710b391c5afc0a4aaa282a9a337784' -o "$work/haua.tar.gz"
fi
(cd "$work"; echo '9a3e71f45f6065772a4ebb5e2b0279d692cff81e268a14b68b0c87ea80ed566b  haua.tar.gz'|sha256sum -c -)
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python hauascan.py "$work" "$work/chart.png" > "$work/report"
diff -u hauascan.txt "$work/report"
cmp hauascan.png "$work/chart.png"
run_python -m unittest test_hauascan
lean +leanprover/lean4:v4.36.0 HauaScan.lean
