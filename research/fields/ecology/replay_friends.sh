#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export FRIENDS_DATA="${FRIENDS_DATA:-$work}"
if [ "$FRIENDS_DATA" = "$work" ]; then
 base=$(python3 -c 'from friends import BASE; print(BASE)')
 for year in 2008 2009 2014 2017; do
  village=1
  if [ "$year" = 2008 ]; then village=2; fi
  for kind in allies kinship cooperation; do
   f="village-$village-$kind-$year.csv"
   curl -qfsSL --retry 2 "$base$f" -o "$work/$f"
  done
 done
fi
python3 friends.py "$FRIENDS_DATA" > "$work/result"
diff -u friends.txt "$work/result"
python3 -m unittest test_friends
lean +leanprover/lean4:v4.36.0 Friends.lean
