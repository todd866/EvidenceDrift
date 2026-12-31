#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0338785'
if [ -z "${CARRIED_DIR:-}" ]; then
    CARRIED_DIR=$work
    curl -fsSL --retry 2 "$base&type=manuscript" -o "$work/beads.xml"
    for i in 7 8; do
        curl -fsSL --retry 2 "$base.s00$i&type=supplementary" -o "$work/s$i"
    done
fi
run_carried_python() {
    uv run --python 3.13 --with openpyxl==3.1.5 python "$@"
}
run_carried_python carried.py "$CARRIED_DIR" > "$work/result"
diff -u carried.txt "$work/result"
run_carried_python -m unittest test_carried
lean +leanprover/lean4:v4.36.0 Carried.lean
