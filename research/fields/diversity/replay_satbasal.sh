#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 SAT_DATA="$work"
for n in 3 4; do
    curl -qfsSL --retry 2 "https://pmc-oa-opendata.s3.amazonaws.com/PMC8409484.1/mmc$n.xlsx" -o "$work/sat$n.xlsx"
    curl -qfsSL --retry 2 "https://ars.els-cdn.com/content/image/1-s2.0-S0960982221008186-mmc$n.xlsx" -o "$work/pub$n.xlsx"
    cmp "$work/sat$n.xlsx" "$work/pub$n.xlsx"
done
(cd "$work"; sha256sum -c - <<'HASH'
fb8f6e25d4a2383c66aff122d78438ce0515c626ecbad24f2f134ee3e446e759  sat3.xlsx
ceeaaad33e6f75527bbc4d7e1fa52c8c96142a6b3a2ea58ee887e7e77bb888f8  sat4.xlsx
HASH
)
run_python(){
    uv run --python 3.13 --with numpy==2.4.3 --with matplotlib==3.10.8 --with openpyxl==3.1.5 python -B "$@"
}
run_python satbasal.py "$work" "$work/chart.png" > "$work/report"
diff -u satbasal.txt "$work/report"
cmp satbasal.png "$work/chart.png"
run_python -m unittest test_satbasal
lean +leanprover/lean4:v4.36.0 SatBasal.lean
