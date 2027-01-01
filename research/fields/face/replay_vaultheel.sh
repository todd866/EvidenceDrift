#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com'
curl -fsSL --retry 3 "$base/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf" -o "$work/sk2.pdf"
curl -fsSL --retry 3 "$base/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf" -o "$work/vault.pdf"
curl -fsSL --retry 3 'https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz' -o "$work/chain.gz"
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
run_python(){
  uv run --python 3.13 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_python vaultheel.py "$work" > "$work/report"
diff -u vaultheel.txt "$work/report"
run_python -m unittest test_vaultheel
lean +leanprover/lean4:v4.36.0 VaultHeel.lean
