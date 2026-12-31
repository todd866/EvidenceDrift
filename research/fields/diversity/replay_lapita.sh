#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -z "${LAPITA:-}" ]; then
    LAPITA=$work
    curl -fsSL --retry 2 https://www.deschutesmeridian.com/IAOS/pdf/reepmeyer_2009.pdf -o "$work/t.pdf"
    curl -fsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/Vanuatu_2020_published_online.pdf -o "$work/v.pdf"
    for id in 5515717 5882562 11554418; do
        curl -fsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC$id.1/PMC$id.1.xml" -o "$work/$id.xml"
    done
    mv "$work/11554418.xml" "$work/s.xml"
fi
export LAPITA
(cd "$LAPITA" && sha256sum -c - <<'HASH'
cba78469a9985af56186b662723f7c6d97be83e4cefc77a8038eb2ca4b13c662  t.pdf
ce6d0015b7703111ca576226774a249ffc816b25dbcfc78cc4974fc82e6cb344  v.pdf
9a05a064248468dbb9be3e663d58387a82b6a02b1ee3c04e076e23b531392b4e  5515717.xml
27c261762eb18c89a4cc81f49200988b1cefe639dc5bc2c1137841491bba7f26  5882562.xml
5784f385924ae54c997c2ec0141f4f846bb1487833f1dc6abc13c0db8ae2ba58  s.xml
HASH
)
run_lapita() {
    uv run --python 3.13 --with pymupdf==1.28.2 python "$@"
}
run_lapita lapita.py "$LAPITA" > "$work/result"
diff -u lapita.txt "$work/result"
run_lapita -m unittest test_lapita
lean +leanprover/lean4:v4.36.0 Lapita.lean
