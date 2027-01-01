#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://raw.githubusercontent.com/trevorcousins/cobraa/a7747a642f8022db087c13fbc1df3440ee093ff3
for mod in BaumWelch BaumWelch_path transition_matrix transition_matrix_path utils; do
    curl -qfsSL --retry 2 "$base/$mod.py" -o "$work/$mod.py"
done
(cd "$work"; sha256sum -c - <<'HASH'
047c011ec57880d7357d0a1e083a3bcc826d56666b797c11d48f533d40222798  BaumWelch.py
3c55698329ef5477bcc556474093573ac8d861644730dcc1fb8e6031ccda781f  BaumWelch_path.py
3dd56ffca3c4170a323eb337d7e4efe7235d542de31abbab4aa61d5d06fcf8a2  transition_matrix.py
5f07f797958fb500634bbd3886882c7768fb1dc6d3d48cd3ede000fe7196b840  transition_matrix_path.py
2fcdf3b711bae80f8511492ebcd78e1b92517a42e13f8e8a8856f82d85a5b024  utils.py
HASH
)
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1/PMC11985351.1.pdf -o "$work/cmain"
mkdir "$work/model_fits"
models=https://raw.githubusercontent.com/apragsdale/african-structure-paper/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models
head -5 stem-inputs.tsv | while read -r path digest; do
    curl -qfsSL --retry 2 "$models/$path" -o "$work/$path"
done
export PYTHONPATH="$work"
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg; uv run --python 3.11 --with numpy==1.26.4 --with numba==0.61.2 --with scipy==1.15.3 --with pandas==2.2.3 --with matplotlib==3.10.3 --with psutil==7.0.0 --with joblib==1.5.1 --with pymupdf==1.28.2 --with msprime==1.3.3 --with tskit==0.6.4 python -B -W ignore::DeprecationWarning stemdecode.py "$work" > "$work/report"
diff -u stemdecode.txt "$work/report"
uv run --python 3.11 --with numpy==1.26.4 --with matplotlib==3.10.3 python -B plot_stemdecode.py "$work/report" "$work/chart.png"
cmp stemdecode.png "$work/chart.png"
lean +leanprover/lean4:v4.36.0 StemDecode.lean
