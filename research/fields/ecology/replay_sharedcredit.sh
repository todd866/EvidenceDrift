#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://www.north-slope.org/wp-content/uploads/2022/03
curl -qfsSL --retry 3 "$base/Braund_AEWC16_Bowhead_Sharing_Report_5-23-18.pdf" -o "$work/b.pdf"
curl -qfsSL --retry 3 "$base/SC-66a-BRG06.suydam.pdf" -o "$work/y.pdf"
run_python() {
    uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.18.1 --with numpy==2.6.0 python -B "$@"
}
run_python sharedcredit.py "$work/b.pdf" "$work/y.pdf" > "$work/report"
diff -u sharedcredit.txt "$work/report"
export TIMING_DIR="$work"
run_python -m unittest test_sharedcredit
lean +leanprover/lean4:v4.36.0 SharedCredit.lean
