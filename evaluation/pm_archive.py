"""Read one PMDB comment table in a Zenodo tar and export directed notice links.

Offsets point at gzip data. Confirm the member in the release's toc.dat first.
The compressed hash identifies this extract, not the entire archive.
"""

import argparse
import gzip
import hashlib
import io
import json
import re
import tarfile
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen

V37 = "https://zenodo.org/api/records/14616021/files/pmdb_20250107_235055.tar/content"
TYPES = {
    b"ExpressionOfConcernFor",
    b"ExpressionOfConcernIn",
    b"RetractionOf",
    b"RetractionIn",
}
BLOCK = 512
MAX_COMPRESSED = 64 << 20
MAX_EXPANDED = 512 << 20
MAX_LINE = 1024


def fetch(url, offset, length, member):
    """Read only the requested member and its header."""
    if offset < BLOCK or offset % BLOCK or not 0 < length <= MAX_COMPRESSED:
        raise ValueError("bad payload offset or length")
    if not re.fullmatch(r"[0-9]+\.dat\.gz", member):
        raise ValueError("expected the numbered COPY member basename")
    start, end = offset - BLOCK, offset + length - 1
    headers = {"Range": f"bytes={start}-{end}", "Accept-Encoding": "identity"}
    with urlopen(Request(url, headers=headers), timeout=120) as response:
        content_range = response.headers.get("Content-Range", "")
        extent = re.fullmatch(rf"bytes {start}-{end}/([0-9]+)", content_range)
        size = response.headers.get("Content-Length")
        if (
            response.status != 206
            or not extent
            or int(extent[1]) <= end
            or response.headers.get("Content-Encoding", "identity") != "identity"
            or (size is not None and int(size) != BLOCK + length)
        ):
            raise ValueError("server did not return the requested identity byte range")
        header = response.read(BLOCK)
        # frombuf checks the tar checksum. No pathname is extracted to disk.
        entry = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
        if (
            header[257:263] not in (b"ustar\0", b"ustar ")
            or entry.type not in (tarfile.REGTYPE, tarfile.AREGTYPE)
            or entry.size != length
            or entry.name.split("/")[-1] != member
        ):
            raise ValueError("unexpected tar member type, name or size")
        payload = response.read(length + 1)
        if len(payload) != length:
            raise ValueError("wrong compressed body length")
    return payload, {
        "url": url,
        "content_range": content_range,
        "member": entry.name,
        "offset": offset,
        "length": length,
        "compressed_sha256": hashlib.sha256(payload).hexdigest(),
    }


def filter_comments(payload, output):
    """Keep link multiplicity. A fourth column means PMID version is second."""
    counts, unresolved, versions = Counter(), Counter(), Counter()
    total = expanded = width = 0
    ended = False
    output.write(b"pmid\tref_type\tref_pmid\n")
    with gzip.GzipFile(fileobj=io.BytesIO(payload), mode="rb") as stream:
        # Consume through EOF, including the COPY footer, to verify gzip CRC and size.
        while line := stream.readline(MAX_LINE + 1):
            expanded += len(line)
            if expanded > MAX_EXPANDED or len(line) > MAX_LINE:
                raise ValueError("COPY data exceed configured limits")
            if ended:
                if line.strip():
                    raise ValueError("unexpected data after COPY footer")
                continue
            row = line.rstrip(b"\r\n")
            if row == b"\\.":
                ended = True
                continue
            total += 1
            fields = row.split(b"\t")
            width = width or len(fields)
            if width not in (3, 4) or len(fields) != width:
                raise ValueError("unexpected or inconsistent comment column count")
            if width == 4 and not fields[1].isdigit():
                raise ValueError("invalid PMID version")
            pmid, kind, target = fields[0], fields[-2], fields[-1]
            if not pmid.isdigit() or not kind:
                raise ValueError("invalid comment row")
            if kind not in TYPES:
                continue
            name = kind.decode("ascii")
            if target in (b"\\N", b"0"):
                unresolved[name] += 1
                continue
            if not target.isdigit() or int(pmid) <= 0 or int(target) <= 0:
                raise ValueError("invalid linked PMID")
            output.write(b"\t".join((pmid, kind, target)) + b"\n")
            counts[name] += 1
            if width == 4:
                versions[fields[1].decode("ascii")] += 1
    if not ended or not counts:
        raise ValueError("missing COPY footer or no notice links in comment table")
    return {
        "comment_rows": total,
        "expanded_bytes": expanded,
        "columns": width,
        "links": dict(counts),
        "unresolved": dict(unresolved),
        "linked_pmid_versions": dict(versions),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--version", default="37")
    parser.add_argument("--url", default=V37)
    parser.add_argument("--offset", type=int, default=1024)
    parser.add_argument("--length", type=int, default=19802177)
    parser.add_argument("--member", default="3729.dat.gz")
    parser.add_argument("--sha256", help="expected SHA-256 of compressed member")
    parser.add_argument("--provenance", type=Path, help="default OUTPUT.json")
    args = parser.parse_args()
    provenance = args.provenance or Path(str(args.output) + ".json")
    if provenance.resolve() == args.output.resolve():
        parser.error("provenance and TSV must have different names")
    if args.url == V37 and args.version not in ("37", "v37"):
        parser.error("supply the corresponding archive URL for this version")
    payload, report = fetch(args.url, args.offset, args.length, args.member)
    if args.sha256 is not None and args.sha256.lower() != report["compressed_sha256"]:
        raise ValueError("compressed member hash mismatch")
    report["version"] = args.version
    with TemporaryDirectory(dir=args.output.parent) as tmp:
        staged = Path(tmp) / "links.tsv"
        with staged.open("wb") as output:
            report.update(filter_comments(payload, output))
        with staged.open("rb") as data:
            report["tsv_sha256"] = hashlib.file_digest(data, "sha256").hexdigest()
        metadata = json.dumps(report, indent=2, sort_keys=True) + "\n"
        with TemporaryDirectory(dir=provenance.parent) as side:
            manifest = Path(side) / "provenance.json"
            manifest.write_text(metadata, encoding="utf-8")
            staged.replace(args.output)
            manifest.replace(provenance)
    print(metadata, end="")


if __name__ == "__main__":
    main()
