#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export BACHO_DIR="${1:-$work}"
if [ "$#" -eq 0 ]; then
    osf=https://files.osf.io/v1/resources/tk9dc/providers/osfstorage
    curl -qfsSL --retry 2 "$osf/60e2f40731881a03b0635ff8" -o "$work/bksr62.csv"
    curl -qfsSL --retry 2 "$osf/60e2f3eef83de2039fafdc18" -o "$work/bko62.csv"
    curl -qfsSL --retry 2 "$osf/60e2f3edf83de20396b05ed4" -o "$work/bke61.csv"
    curl -qfsSL --retry 2 "$osf/60e2f405ef8b3f03abbe0596" -o "$work/bkt61.csv"
    curl -qfsSL --retry 2 "$osf/60e2f3ecef8b3f03abbe04fc" -o "$work/bkinv62.csv"
    curl -qfsSL --retry 2 "$osf/60e2f401f83de2039fafdc74" -o "$work/bkj62.xls"
    curl -qfsSL --retry 2 "$osf/60e2f40af83de2039eafdc66" -o "$work/warm62.csv"
    curl -qfsSL --retry 2 https://pure.mpg.de/rest/items/item_3342394_15/component/file_3342399/content -o "$work/bkt61.pdf"
fi
(cd "$BACHO_DIR" && sha256sum -c -) <<'HASHES'
b51f6eeb10bdefe87a90b566d8a8ba97664beba88c957dc6405ca26481f76945  bksr62.csv
ae1e2348a2457c37588beca2c31e91097039f4061d9bc5d4bb958b5d61402855  bko62.csv
7a5ff080bf0bfe50ec996a14fa8536bdada886b15c0dd94893a2b67bac2f0c94  bke61.csv
363886a32a66db325885d7506956fde4ca5559617f84cb6be5e768540e13c35d  bkt61.csv
855dc0e8af67fdaad3e697333517e840b62820c2535942c19438d16b1380054e  bkinv62.csv
c9798255a84080d43ff1e9cabaedb633773b0953b5c1e88225dba8671695c396  bkj62.xls
06b402c6db0f9972d26da5c4981200cdf86e8208d049edc2c266822a58294ea6  warm62.csv
ee443bf2ad741d667e8868f25189907b3fb531bd4dc286b1f51151d68c10998e  bkt61.pdf
HASHES
run_python(){
    uv run --python 3.13 --with pymupdf==1.28.2 --with xlrd==2.0.2 python -B "$@"
}
run_python bachosr.py "$BACHO_DIR" > "$work/report"
diff -u bachosr.txt "$work/report"
run_python -m unittest test_bachosr
lean +leanprover/lean4:v4.36.0 BachoSr.lean
