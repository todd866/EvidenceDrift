#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://raw.githubusercontent.com/D-PLACE/dplace-dataset-binford/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf
for f in societies.csv data.csv; do
    curl -fsSL --retry 2 "$base/$f" -o "$work/$f"
done
curl -fsSL --retry 2 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_10m_coastline.geojson -o "$work/coast.json"
run_density_python() {
    uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 --with pandas==2.3.3 python "$@"
}
run_density_python density.py "$work" > "$work/result"
diff -u density.txt "$work/result"
run_density_python -m unittest test_density
lean +leanprover/lean4:v4.36.0 Density.lean
