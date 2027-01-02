#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export SOURCE="$work/source.xml"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC5770324.2/PMC5770324.2.xml -o "$SOURCE"
(cd "$work"; echo 'bb3479df04b1ef5eaaf2708554f2cdc8cbf9cba9cd54d1e3ebda3e4d850cc802  source.xml'|sha256sum -c -)
uv run --with numpy==2.6.0 python -B growthmix.py "$SOURCE" > "$work/report"
diff -u growthmix.txt "$work/report"
uv run --with numpy==2.6.0 python -B -m unittest test_growthmix
lean +leanprover/lean4:v4.36.0 GrowthMix.lean
