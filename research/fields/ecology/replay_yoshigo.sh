#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 yoshigo.py > "$work/result"
diff -u yoshigo.txt "$work/result"
python3 -m unittest test_yoshigo
lean +leanprover/lean4:v4.36.0 Yoshigo.lean
if [ -n "${YOSHIGO_DATA:-}" ]; then
 uv run --with pymupdf==1.28.2 python check_yoshigo.py "$YOSHIGO_DATA" > "$work/extra"
 diff -u yoshigo_checks.txt "$work/extra"
fi
