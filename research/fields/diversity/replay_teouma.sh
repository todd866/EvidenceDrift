#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export HOWELL=${HOWELL:-$work/howell.csv} OPENBLAS_NUM_THREADS=1
if [ ! -f "$HOWELL" ]; then
    curl -fsSL --retry 2 https://volweb.utk.edu/~auerbach/Howell.csv -o "$work/howell.csv"
fi
echo "5a873234fe295309365c02eb328ebb3220b8009b63f79e0803466c83f8a090b4  $HOWELL" | sha256sum -c
run_teouma() {
    uv run --python 3.13 --with numpy==2.3.5 python "$@"
}
run_teouma teouma.py "$HOWELL" > "$work/result"
diff -u teouma.txt "$work/result"
run_teouma -m unittest test_teouma
lean +leanprover/lean4:v4.36.0 Teouma.lean
