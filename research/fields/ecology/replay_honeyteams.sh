#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://gurven.anth.ucsb.edu/sites/secure.lsit.ucsb.edu.anth.d7_gurven/files/sitefiles/papers/hooperetal2015philtrans.pdf' -o "$work/article"
uv run --python 3.13 --with pymupdf==1.26.5 python -B honeyteams.py "$work/article" > "$work/report"
diff -u honeyteams.txt "$work/report"
HONEY_PDF="$work/article" uv run --python 3.13 --with pymupdf==1.26.5 python -B test_honeyteams.py
lean +leanprover/lean4:v4.36.0 HoneyTeams.lean
