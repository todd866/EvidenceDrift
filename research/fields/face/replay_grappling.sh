#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 https://osf.io/download/7r2mg/ -o "$work/study.sav"
export OPENBLAS_NUM_THREADS=1
run_analysis(){
  uv run --python 3.13 --with pyreadstat==1.3.2 --with pandas==2.3.3 --with scipy==1.17.1 python -B "$@"
}
run_analysis grappling.py "$work/study.sav" > "$work/result"
diff -u grappling.txt "$work/result"
run_analysis -m unittest test_grappling
lean +leanprover/lean4:v4.36.0 Grappling.lean
