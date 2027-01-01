#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://pmc-oa-opendata.s3.amazonaws.com
fetch_summary(){
    if [ -n "${VAULT_CACHE:-}" ] && [ -f "$VAULT_CACHE/$2" ]; then
        cp "$VAULT_CACHE/$2" "$work/$2"
    else
        curl -qfsSL --retry-all-errors --retry-delay 1 --retry 20 "$1" -o "$work/$2"
    fi
}
fetch_summary "$base/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf" vault.pdf
fetch_summary "$base/PMC10654897.1/41467_2023_43237_MOESM4_ESM.pdf" data.pdf
fetch_summary "$base/PMC10654897.1/PMC10654897.1.txt" PMC10654897.1.txt
if [ -n "${VAULT_CACHE:-}" ]; then
    for f in "$VAULT_CACHE"/GCST902703??.h.tsv.gz.* "$VAULT_CACHE"/GCST902703??.h.tsv.gz-meta.yaml; do
        if [ -f "$f" ]; then cp "$f" "$work/"; fi
    done
fi
run_python(){
    uv run --python 3.13 --with numpy==2.6.0 --with openpyxl==3.1.5 --with pyliftover==0.4.1 --with pymupdf==1.26.5 python -B "$@"
}
run_python vaultmatch.py "$work" > "$work/report"
diff -u vaultmatch.txt "$work/report"
run_python -m unittest test_vaultmatch
lean +leanprover/lean4:v4.36.0 VaultMatch.lean
