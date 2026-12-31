#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export C=${C:-$work/c.pdf} W=${W:-$work/w.pdf}
if [ ! -f "$C" ]; then
    curl -fsSL --retry 2 'https://openresearch-repository.anu.edu.au/bitstream/1885/74195/2/01_Clark_Stone_tools_from_the_ancient_2014.pdf' -o "$work/c.pdf"
fi
if [ ! -f "$W" ]; then
    curl -fsSL --retry 2 'https://scholarsbank.uoregon.edu/bitstreams/cc5c5512-c9ad-4b08-8ff5-8d06d0e6dbcd/download' -o "$work/w.pdf"
fi
echo "a876a23c9701a8aa42791f9a8dbe3546fe762df0a1e23d8579562ca03b950d1f  $C" | sha256sum -c
echo "05016f5b56be229e6c9e61cb6627f4b4a8081ed0cc9dab58bf6e0ef122a26274  $W" | sha256sum -c
run_lapaha() {
    uv run --python 3.13 --with pymupdf==1.28.2 python "$@"
}
run_lapaha lapaha.py "$C" "$W" > "$work/result"
diff -u lapaha.txt "$work/result"
run_lapaha -m unittest test_lapaha
lean +leanprover/lean4:v4.36.0 Lapaha.lean
