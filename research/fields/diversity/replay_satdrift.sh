#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 SAT_DATA="$work"
for n in 4; do
    curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC8409484.1/mmc$n.xlsx" -o "$work/sat$n.xlsx"
    curl -qfsSL --retry 2 "https://ars.els-cdn.com/content/image/1-s2.0-S0960982221008186-mmc$n.xlsx" -o "$work/pub$n.xlsx"
    cmp "$work/sat$n.xlsx" "$work/pub$n.xlsx"
done
curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC8409484.1/mmc1.pdf" -o "$work/sat1.pdf"
(cd "$work"; sha256sum -c - <<'HASH'
498c127ac273256dc1318bee3d92df957031654f2c48901e1ebee0509d56464e  sat1.pdf
ceeaaad33e6f75527bbc4d7e1fa52c8c96142a6b3a2ea58ee887e7e77bb888f8  sat4.xlsx
HASH
)
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python -B "$@"
}
run_python satdrift.py "$work" "$work/chart.png" > "$work/report"
diff -u satdrift.txt "$work/report"
cmp satdrift.png "$work/chart.png"
run_python -m unittest test_satdrift
lean +leanprover/lean4:v4.36.0 SatDrift.lean
