#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 hosts.py > "$work/result"
diff -u hosts.txt "$work/result"
python3 -m unittest test_hosts
lean +leanprover/lean4:v4.36.0 Hosts.lean
