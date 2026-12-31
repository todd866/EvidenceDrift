#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://static-content.springer.com/esm/art%3A10.1007%2F
if [ -z "${REFERENCE_DATA:-}" ]; then
    REFERENCE_DATA=$work
    curl -fsSL --retry 2 "${base}s41982-024-00206-x/MediaObjects/41982_2024_206_MOESM1_ESM.xlsx" -o "$work/ref.xlsx"
    curl -fsSL --retry 2 "${base}s10816-023-09635-4/MediaObjects/10816_2023_9635_MOESM1_ESM.docx" -o "$work/original.docx"
fi
export REFERENCE_DATA
run_reference_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 python "$@"
}
run_reference_python reference.py "$REFERENCE_DATA" > "$work/result"
diff -u reference.txt "$work/result"
run_reference_python -m unittest test_reference
lean +leanprover/lean4:v4.36.0 Reference.lean
