#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 https://codeload.github.com/rmcelreath/cchunts/tar.gz/32f45a5f14cd65aed76dbd89381f7604a236ce0d -o "$work/data.tgz"
run_python(){
    uv run --python 3.12 --with rdata==1.0.0 --with pandas==2.3.3 --with numpy==2.3.4 python -B "$@"
}
run_python huntwidth.py "$work/data.tgz" > "$work/report"
diff -u huntwidth.txt "$work/report"
run_python -m unittest test_huntwidth
lean +leanprover/lean4:v4.36.0 HuntWidth.lean
