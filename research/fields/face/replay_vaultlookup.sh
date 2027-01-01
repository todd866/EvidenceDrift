#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com
gwas=https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90270001-GCST90271000/GCST90270327/GCST90270327.tsv.gz
fetch_summary(){
    if [ -n "${VAULT_CACHE:-}" ] && [ -f "$VAULT_CACHE/$2" ]; then
        cp "$VAULT_CACHE/$2" "$work/$2"
    else
        curl -qfsSL --retry-all-errors --retry-delay 1 --retry 20 "$1" -o "$work/$2"
    fi
}
fetch_summary "$base/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf" sk2.pdf
fetch_summary "$base/PMC12776260.2/media-1.xlsx" media-1.xlsx
fetch_summary "$base/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf" vault.pdf
fetch_summary https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz chain.gz
fetch_summary "$gwas" global.gz
fetch_summary "$gwas-meta.yaml" main.yaml
run_python(){
    uv run --python 3.13 --with openpyxl==3.1.5 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_python vaultlookup.py "$work" > "$work/report"
diff -u vaultlookup.txt "$work/report"
run_python -m unittest test_vaultlookup
lean +leanprover/lean4:v4.36.0 VaultLookup.lean
