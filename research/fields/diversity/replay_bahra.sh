#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0003598X25000134/resource/name/S0003598X25000134sup00'
for file in 1.docx 2.pdf; do
    curl -qfsSL --retry 2 "$base$file" -o "$work/ware$file"
done
(cd "$work"; sha256sum -c - <<'HASH'
4c89de746a0c63f28fb5035bc99333f14c7b149a70fcf34916c99fe2e77e1c53  ware1.docx
061368a97780c9b4c65cda107df789bf4852ea53e7655ed90d7960fd0e09239b  ware2.pdf
HASH
)
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with pymupdf==1.28.2 --with matplotlib==3.10.8 python -B "$@"
}
run_python bahra.py "$work" "$work/chart.png" > "$work/report"
diff -u bahra.txt "$work/report"
cmp bahra.png "$work/chart.png"
run_python -m unittest test_bahra
lean +leanprover/lean4:v4.36.0 Bahra.lean
