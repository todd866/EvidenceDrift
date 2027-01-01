#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ -n "${DIVE_CACHE:-}" ]; then
  for f in "$DIVE_CACHE"/GCST*.h.tsv.gz* "$DIVE_CACHE"/continuous-3148-both_sexes-irnt.tsv.bgz.* "$DIVE_CACHE"/heel.gz "$DIVE_CACHE"/reverse.gz; do
    if [ -f "$f" ]; then ln -s "$f" "$work/"; fi
  done
else
curl -fsSL --retry 3 "https://hgdownload.soe.ucsc.edu/goldenPath/hg38/liftOver/hg38ToHg19.over.chain.gz" -o "$work/reverse.gz"
if [ -n "${HEEL_GZ:-}" ]; then
  ln -s "$HEEL_GZ" "$work/heel.gz"
else
  url='https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/Biobank2-British-Bmd-As-C-Gwas-SumStats.txt.gz'
  for try in 1 2 3 4 5; do
    curl -fsSL --connect-timeout 20 --speed-limit 1000 --speed-time 90 -C - "$url" -o "$work/heel.gz" && break
    sleep 5
  done
fi
fi
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_python divevault.py "$work" > "$work/report"
diff -u divevault.txt "$work/report"
run_python -m unittest test_divevault
lean +leanprover/lean4:v4.36.0 DiveVault.lean
