#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 HAUA="$work"
get_file(){
    if [ -f "$1/$2" ]; then cp "$1/$2" "$work/$2"
    else curl -qfsSL --retry 2 "$3" -o "$work/$2"
    fi
}
get_file "${1:-$work}" haua0.pdf 'https://www.seafront-project.com/PDFs/2026-Arniz-Mateos-et-al.pdf'
get_file "${1:-$work}" haua1.pdf 'https://researchonline.ljmu.ac.uk/id/eprint/2400/1/Prendergast%20et%20al.%202015%20Changing%20patterns%20of%20eastern%20Mediterranean%20shell%EF%AC%81sh%20exploitation%20in%20the%20Late%20Glacial%20and%20Early%20Holocene.pdf'
get_file "${1:-$work}" haua-tree.json 'https://api.github.com/repos/Rosarniz/LIBS-imaging-Haua-Fteah/git/trees/40f0ba4d5d710b391c5afc0a4aaa282a9a337784?recursive=1'
(cd "$work"; sha256sum -c - <<'HASH'
8c0ccd77059b38c3acbb43fcffef8afc1b21d48d3133fb588f655cb2ac5e13c8  haua0.pdf
72eb5912a529f3e48105aba1c8f045848c9a5648c5bbc970d8091df21944bb46  haua1.pdf
HASH
)
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 --with pymupdf==1.28.2 python -B "$@"
}
run_python hauaseason.py "$work" "$work/chart.png" > "$work/report"
diff -u hauaseason.txt "$work/report"
cmp hauaseason.png "$work/chart.png"
run_python -m unittest test_hauaseason
lean +leanprover/lean4:v4.36.0 HauaSeason.lean
