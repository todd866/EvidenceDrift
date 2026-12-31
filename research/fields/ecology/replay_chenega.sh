#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 1 ]; then
    python3 - "$1" <<'PY'
import hashlib,sys
with open(sys.argv[1],"rb") as f:
    if hashlib.sha256(f.read()).hexdigest() != "164dabe79f28fc8a718d6aa73d98b801c4187fc0c73e770f4900451072e7137d":
        raise SystemExit("Check edition of TP139")
PY
fi
python3 chenega.py > "$work/result"
diff -u chenega.txt "$work/result"
python3 -m unittest test_chenega
lean +leanprover/lean4:v4.36.0 Chenega.lean
