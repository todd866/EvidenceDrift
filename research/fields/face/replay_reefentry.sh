#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export REEF_DATA="$tmp"
curl -qfsSL --retry 3 'https://www.headlinejeju.co.kr/news/articleViewAmp.html?idxno=559016' > "$tmp/h"
curl -qfsSL --retry 3 'https://www.khan.co.kr/article/202310192136015' > "$tmp/k"
run_python(){
  uv run --python 3.13 --with pymupdf==1.26.5 --with scipy==1.17.1 python -B "$@"
}
run_python reefentry.py > "$tmp/out"
diff -u reefentry.txt "$tmp/out"
run_python -m unittest test_reefentry
lean +leanprover/lean4:v4.36.0 ReefEntry.lean
