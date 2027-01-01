#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL --retry 3 'https://osf.io/download/rzmjc/' -o "$work/bouts.sav"
echo "ed35fb7c22dbca85cd62f64b0a55331fc7101674fd2aad9bdbbba430ab065477  $work/bouts.sav" | sha256sum -c -
run_python(){
  uv run --python 3.13 --with numpy==2.6.0 --with pyreadstat==1.3.2 --with pandas==2.3.3 python -B "$@"
}
run_python rematch.py "$work/bouts.sav" > "$work/result"
diff -u rematch.txt "$work/result"
run_python -m unittest test_rematch
lean +leanprover/lean4:v4.36.0 Rematch.lean
