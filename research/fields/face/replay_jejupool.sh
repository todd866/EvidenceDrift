#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -qfsSL --retry 3 'https://pmc-oa-opendata.s3.amazonaws.com/PMC12129667.1/PMC12129667.1.xml' -o "$work/jej.xml"
curl -qfsSL --retry 3 'https://raw.githubusercontent.com/aguilar-gomez/haenyeo/186ed215a05a8806988a0fcd7c421d3cee78def6/9.DemographicInference/generateFrq.sh' -o "$work/generateFrq.sh"
curl -qfsSL --retry 3 'https://rest.ensembl.org/variation/homo_sapiens/rs66930627?pops=1;content-type=application/json' -o "$work/var"
(cd "$work"; sha256sum -c <<'END'
87063e1eae4f8bb5a1f57d81e906a5bbbf329d4cf32e1615193660db6e00d1c7  jej.xml
8ef1728980e5aca17703f9d0a89daa07f316b2979e64aec97056728ffd84879e  generateFrq.sh
END
)
python3 -B jejupool.py "$work" > "$work/out"
diff -u jejupool.txt "$work/out"
python3 -B -m unittest test_jejupool
lean +leanprover/lean4:v4.36.0 JejuPool.lean
