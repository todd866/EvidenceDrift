#!/bin/sh
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
SEAL_DATA=$(cd "${1:-$work}" && pwd)
export SEAL_DATA
cd "$(dirname "$0")"
if [ "$#" -eq 0 ]; then
    fetch(){
        curl -qfsSL --retry 2 --max-time 180 "https://wiredspace.wits.ac.za/server/api/core/bitstreams/$1/content" > "$work/$2"
    }
    fetch d7cb1f8c-b5ea-4183-a06d-0293752e0667 p
    fetch d7e2f2b2-88b9-447a-bbe5-ad2d0a29a11e th
fi
run_python(){ uv run --python 3.13 --with pymupdf==1.28.2 python -B "$@"; }
for f in sealvisits missedshare; do
    run_python "$f.py" "$SEAL_DATA" > "$work/report"
    diff -u "$f.txt" "$work/report"
done
run_python -m unittest test_sealvisits
lean +leanprover/lean4:v4.36.0 SealVisits.lean
