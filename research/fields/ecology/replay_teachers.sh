#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 teachers.py > "$work/result"
diff -u teachers.txt "$work/result"
python3 -m unittest test_teachers
lean +leanprover/lean4:v4.36.0 Teachers.lean
