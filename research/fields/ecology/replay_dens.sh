#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export ART=${ART:-$work/a.pdf} BOOK=${BOOK:-$work/t.pdf}
if [ ! -f "$ART" ]; then
    curl -fsSL --retry 2 https://paleoanthro.org/media/journal/content/PA20120145.pdf -o "$work/a.pdf"
fi
if [ ! -f "$BOOK" ]; then
    curl -fsSL --retry 2 'https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf' -o "$work/t.pdf"
fi
export SUP=${SUP:-$work/s.pdf}
if [ ! -f "$SUP" ]; then
    curl -fsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC8478944.1/mmc1.pdf -o "$work/s.pdf"
fi
echo "c268999ca7d31b593c854f1194f4d185bb369fe82bb2bb186277f13bfc276fe8  $SUP" | sha256sum -c
echo "8c90412399af0645770143eb2f287941e4caa546311eb6895b7e30508feff8d2  $ART" | sha256sum -c
echo "b9135cc95db4922b23997377627cd861ea2f31d95719a166570dcdb66e6455ee  $BOOK" | sha256sum -c
run_dens() {
    uv run --python 3.13 --with pymupdf==1.28.2 python "$@"
}
run_dens dens.py "$ART" "$BOOK" "$SUP" > "$work/result"
diff -u dens.txt "$work/result"
run_dens -m unittest test_dens
lean +leanprover/lean4:v4.36.0 Dens.lean
