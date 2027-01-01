#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 https://www.intcal.org/curves/intcal20.14c -o "$work/intcal20"
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 python -B "$@"
}
run_python tyfish.py "$work/intcal20" > "$work/report"
diff -u tyfish.txt "$work/report"
run_python -m unittest test_tyfish test_sdg
lean +leanprover/lean4:v4.36.0 TyFish.lean
