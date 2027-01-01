#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx -o "$work/hub.xlsx"
    curl -qfsSL --retry 2 https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_06m_p.grd -o "$work/earth68.grd"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
    curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf -o "$work/fus69.pdf"
    curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM3_ESM.xlsx -o "$work/post69.xlsx"
    base=https://raw.githubusercontent.com/poseidon-framework/aadr-archive/7406a4162bbde48dbae41dc8e68381a30ce0116e
    for p in AADR_v54_1_p1_1240K_BeyondAncient AADR_v54_1_p1_1240K_EuropeAncient AADR_v62_1240K_BeyondAncient AADR_v62_1240K_EuropeAncientNorth AADR_v62_1240K_EuropeAncientSouth; do
        curl -qfsSL --retry 2 "$base/$p/$p.janno" -o "$work/$p.janno"
    done
fi
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg HUB_DIR="${1:-$work}"
(cd "$HUB_DIR" && sha256sum -c -) <<'HASHES'
d1ed2cffdf2f524f2bfe676d96862ea0b7ada487f9225aec19bd9112fd7d76d5  fus69.pdf
d962415de76cb80d373c2577db33deabb9d721042e1a1c9db56ff5943c2741f7  post69.xlsx
0329dd245f4e4ad86a5d5212d7cb9e8be720b24416afa54185237d1d0fcaf285  AADR_v54_1_p1_1240K_BeyondAncient.janno
7dbf495cd9aae5a234de162c5c15cd52f472c3efce02d43423bd8051f85ace1d  AADR_v54_1_p1_1240K_EuropeAncient.janno
2fed04a27c335cc04b4de08c9608786638bff29abb0b2a17583b09bd8b529d17  AADR_v62_1240K_BeyondAncient.janno
0c8a106a54d9fbf9d6998817f2e9e140b1551ae5ea3ef4086fede04b894d64bd  AADR_v62_1240K_EuropeAncientNorth.janno
27343a8ccc509c95bb7cc102bb76efd9da2add13a5ba79e961ea2f0413a79c05  AADR_v62_1240K_EuropeAncientSouth.janno
HASHES
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with openpyxl==3.1.5 --with rasterio==1.5.0 --with matplotlib==3.10.8 --with pymupdf==1.28.2 python -B "$@"
}
run_python hubarchive.py "$HUB_DIR" > "$work/report"
diff -u hubarchive.txt "$work/report"
run_python -m unittest test_hubarchive
lean +leanprover/lean4:v4.36.0 HubArchive.lean
