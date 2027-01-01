#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    tile=ETOPO_2022_v1_15s_N45E015_surface.tif
    curl -qfsSL --retry 2 "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/$tile" -o "$work/$tile"
    curl -qfsSL --retry 2 https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt -o "$work/spratt2016.txt"
    curl -qfsSL --retry 2 'https://www.ostunimuseo.it/docs/pubblicazioni/2023%20SMA-Esterno%20Parures%20Pal%C3%A9o%202023.pdf' -o "$work/shell70.pdf"
    curl -qfsSL --retry 2 'https://www.ostunimuseo.it/docs/pubblicazioni/2023%20CISAM_SanDomenico_10_Coppola-Pellegrino.pdf' -o "$work/cp70.pdf"
    curl -qfsSL --retry 2 https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf -o "$work/fus69.pdf"
    p=AADR_v62_1240K_EuropeAncientSouth
    curl -qfsSL --retry 2 "https://raw.githubusercontent.com/poseidon-framework/aadr-archive/7406a4162bbde48dbae41dc8e68381a30ce0116e/$p/$p.janno" -o "$work/$p.janno"
fi
export HUB_DIR="${1:-$work}"
(cd "$HUB_DIR" && sha256sum -c -) <<'HASHES'
b4983c653eeb75a5a88d0dd5887192f3416aefa211e147e17a0298404cf2d5ea  ETOPO_2022_v1_15s_N45E015_surface.tif
4e0cdedb99a80ba57cf7df0c2f76c1b6700725e278a2deee952cbec7b87c9a0c  spratt2016.txt
HASHES
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with scipy==1.17.1 --with rasterio==1.5.0 --with pymupdf==1.28.2 python -B "$@"
}
run_python ostuni.py "$HUB_DIR" > "$work/report"
run_python ostunishore.py "$HUB_DIR" >> "$work/report"
diff -u ostuni.txt "$work/report"
run_python -m unittest test_ostuni
lean +leanprover/lean4:v4.36.0 Ostuni.lean
