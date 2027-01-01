#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base='https://pmc-oa-opendata.s3.amazonaws.com'
curl -fsSL --retry 3 "$base/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf" -o "$work/sk2.pdf"
curl -fsSL --retry 3 "$base/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf" -o "$work/vault.pdf"
curl -fsSL --retry 3 'https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz' -o "$work/chain.gz"
run_python(){
  uv run --python 3.13 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_python vaultjoin.py "$work" > "$work/report"
diff -u vaultjoin.txt "$work/report"
run_python -m unittest test_vaultjoin
lean +leanprover/lean4:v4.36.0 VaultJoin.lean
