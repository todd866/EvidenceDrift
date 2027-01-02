#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export BITE_XML="$work/source.xml"
curl -qfsSL --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC8597704.1/PMC8597704.1.xml -o "$BITE_XML"
(cd "$work"; echo '079e25424c88ca62b194282fedba3f7d22bb8dc4497637bb4cf691586e7c8799  source.xml'|sha256sum -c -)
python3 -B bitecounts.py "$BITE_XML" > "$work/report"
diff -u bitecounts.txt "$work/report"
python3 -B laggedpairs.py > "$work/lag"
diff -u laggedpairs.txt "$work/lag"
python3 -B -m unittest test_laggedpairs
lean +leanprover/lean4:v4.36.0 LaggedPairs.lean
