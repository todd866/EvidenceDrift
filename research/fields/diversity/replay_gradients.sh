#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 "https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.0010070&type=printable" -o "$work/rose87.pdf"
    curl -qfsSL --retry 2 "https://journals.plos.org/plosgenetics/article/figure/image?size=original&id=10.1371/journal.pgen.0010070.g006" -o "$work/g87.tif"
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with pillow==13.0.0 --with numpy==2.4.3 --with scipy==1.17.1 --with matplotlib==3.10.8 python -B "$@"
}
run_python gradients.py "$HUB_DIR" "$work/chart.png" > "$work/report"
diff -u gradients.txt "$work/report"
cmp gradients.png "$work/chart.png"
run_python -m unittest test_gradients
lean +leanprover/lean4:v4.36.0 Gradients.lean
