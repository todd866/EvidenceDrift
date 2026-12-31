#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://ars.els-cdn.com/content/image
fetch(){
 if [ -n "${ROUTES_DATA:-}" ]; then cp "$ROUTES_DATA/$1" "$work/$1"
 else curl -qfsSL --retry 2 "$base/1-s2.0-$2" -o "$work/$1"
 fi
 printf '%s  %s\n' "$3" "$work/$1" | sha256sum -c -
}
fetch nash131.xls S0047248413000274-mmc1.xls 91143f4fd42ae79ff7ff680a2fde350086a5290b7cbf05100072fcb495462a7c
fetch nash1.xlsx S0047248416300252-mmc1.xlsx 93ccdb69a6704fceca3761c154ac5f33de9fbc7ad2d37963303f9444d610ca7c
fetch nash2.docx S0047248416300252-mmc2.docx a237c0c662e29e2fb6b2ed86cb22d27f690255d40c1f52e17403ca5251962510
export OPENBLAS_NUM_THREADS=1 ROUTES_DATA="$work"
run_routes_python(){
 uv run --python 3.13 --with numpy==2.4.3 --with xlrd==2.0.2 --with openpyxl==3.1.5 python "$@"
}
run_routes_python centroids.py "$work" > "$work/result"
diff -u centroids.txt "$work/result"
run_routes_python -m unittest test_centroids
lean +leanprover/lean4:v4.36.0 Centroids.lean
