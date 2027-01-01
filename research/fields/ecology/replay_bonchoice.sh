#!/bin/sh
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -gt 0 ]; then
    workdata=$(cd "$1" && pwd)
else
    workdata=$work
    curl -qfsSL --retry 2 'https://evolutionaryanthropology.duke.edu/sites/evolutionaryanthropology.duke.edu/files/file-attachments/Krupenye%20and%20Hare_Bonobos%20prefer%20hinderers_Curr%20Bio_2018.pdf' > "$work/paper"
    curl -qfsSL --retry 2 'https://ars.els-cdn.com/content/image/1-s2.0-S0960982217315865-mmc1.pdf' > "$work/m1"
    curl -qfsSL https://www.jfkominsky.com/PDFs/ManyBabies4.pdf > "$work/mb"
fi
cd "$(dirname "$0")"
export BON_DATA=$workdata
run_python(){ uv run --python 3.13 --with pymupdf==1.28.2 python -B "$@"; }
run_python bonchoice.py "$workdata/m1" > "$work/report"
diff -u bonchoice.txt "$work/report"
run_python -m unittest test_bonchoice
lean +leanprover/lean4:v4.36.0 BonChoice.lean
