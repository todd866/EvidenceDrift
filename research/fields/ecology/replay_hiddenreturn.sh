#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
base=https://raw.githubusercontent.com/manlius/Alaska/6f3803f855c8d7565076e224c33c69a6fd812067/Networks
if [ "$#" -eq 0 ]; then
    for name in Kaktovi Venetie Wainwright; do
        curl -qfsSL --retry 3 "$base/$name.edges" -o "$work/$name.edges"
    done
fi
python3 -B hiddenreturn.py "${1:-$work}" > "$work/report"
diff -u hiddenreturn.txt "$work/report"
python3 -B -m unittest test_hiddenreturn
lean +leanprover/lean4:v4.36.0 HiddenReturn.lean
