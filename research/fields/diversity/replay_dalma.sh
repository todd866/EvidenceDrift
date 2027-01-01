#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 2 'https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0003598X25000134/resource/name/S0003598X25000134sup001.docx' -o "$work/ware1.docx"
for name in intcal13 intcal20; do
    curl -qfsSL --retry 2 "https://intcal.org/curves/$name.14c" -o "$work/$name.14c"
done
(cd "$work"; sha256sum -c - <<'HASH'
4c89de746a0c63f28fb5035bc99333f14c7b149a70fcf34916c99fe2e77e1c53  ware1.docx
0af281d2b559143ea9230c45e3c709137d868b8dbc09abf1ad16739fdb424cbd  intcal13.14c
974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e  intcal20.14c
HASH
)
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 python -B "$@"
}
run_python dalma.py "$work" "$work/chart.png" > "$work/report"
diff -u dalma.txt "$work/report"
cmp dalma.png "$work/chart.png"
run_python -m unittest test_dalma
lean +leanprover/lean4:v4.36.0 Dalma.lean
