#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export BACHO_DIR="${1:-$work}"
if [ "$#" -eq 0 ]; then
    osf=https://files.osf.io/v1/resources/tk9dc/providers/osfstorage
    curl -qfsSL --retry 2 "$osf/60e2f405ef8b3f03abbe0596" -o "$work/bkt61.csv"
    curl -qfsSL --retry 2 "$osf/60e2f3edf83de20396b05ed4" -o "$work/bke61.csv"
    curl -qfsSL --retry 2 "$osf/60e2f439f83de2039eafdcf5" -o "$work/bkmain61"
    curl -qfsSL --retry 2 https://centaur.reading.ac.uk/117104/1/BK_Main_2021.pdf -o "$work/bks61.pdf"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11373871.1/PMC11373871.1.txt -o "$work/flint60"
fi
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 python -B "$@"
}
run_python bachoseason.py "$BACHO_DIR" > "$work/report"
diff -u bachoseason.txt "$work/report"
run_python -m unittest test_bachoseason
lean +leanprover/lean4:v4.36.0 BachoSeason.lean
