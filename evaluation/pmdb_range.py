"""Read two large PMDB COPY tables in ranges. Check the header, byte extent and gzip CRC."""

import gzip
import hashlib
import tarfile
import time
from urllib.request import Request, urlopen

from .pm_archive import V37

MEMBERS = {
    "3717.dat.gz": (20046565888, 443830378),
    "3718.dat.gz": (25672120320, 216127423),
}


def block(start, length):
    end = start + length - 1
    for retry in range(5):
        try:
            with urlopen(
                Request(
                    V37,
                    headers={
                        "Range": f"bytes={start}-{end}",
                        "Accept-Encoding": "identity",
                    },
                ),
                timeout=120,
            ) as response:
                if (
                    response.status != 206
                    or response.headers.get("Content-Range")
                    != f"bytes {start}-{end}/30659330560"
                    or response.headers.get("Content-Encoding", "identity")
                    != "identity"
                ):
                    raise ValueError("wrong PMDB range")
                data = response.read(length + 1)
                if len(data) != length:
                    raise OSError("short PMDB range")
                return data
        except OSError:
            if retry == 4:
                raise
            time.sleep(4 * 2**retry)


def collect(root, name, digest=None):
    offset, size = MEMBERS[name]
    path = root / name
    if not path.exists():
        header = block(offset - 512, 512)
        entry = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
        if (
            entry.name != "pmdb_20250107_235055/" + name
            or entry.size != size
            or not entry.isfile()
        ):
            raise ValueError("unexpected archive header")
        part = path.with_suffix(".pending")
        step = 32 << 20
        with part.open("ab") as out:
            at = out.tell()
            if at > size or (at != size and at % step):
                raise ValueError("partial range on disk")
            for ix in range(at, size, step):
                out.write(block(offset + ix, min(size - ix, step)))
                out.flush()
                print(name, out.tell(), size, flush=True)
                time.sleep(0.6)
        with gzip.open(part, "rb") as fh:
            while fh.read(1 << 20):
                pass
        if digest and hashed(part) != digest:
            raise ValueError("range digest mismatch")
        part.replace(path)
    actual = hashed(path)
    if path.stat().st_size != size or (digest and digest != actual):
        raise ValueError("cached member mismatch")
    print(name, actual, flush=True)
    return path


def hashed(path):
    with path.open("rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()


if __name__ == "__main__":
    import sys
    from pathlib import Path

    for member in reversed(MEMBERS):
        collect(Path(sys.argv[1]), member)
