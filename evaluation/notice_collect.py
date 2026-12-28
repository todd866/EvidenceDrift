"""Cache Crossref work records for a frozen DOI-pair sample, without bylines."""

import json
import sys
import time
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from evaluation.notice_frame import frame
from evaluation.notice_links import doi

COLUMNS = (
    "DOI,title,container-title,created,deposited,update-to,updated-by,alternative-id"
)
BASE = "https://api.crossref.org/works?"
SIZE = 30


def blocks(rows):
    # Keep the exploratory prefix and both endpoints together for early checks.
    data = sorted(
        rows,
        key=lambda r: (
            not r["notice"].startswith("10.1016/"),
            r["kind"],
            r["notice"],
            r["target"],
        ),
    )
    keys = dict.fromkeys(k for r in data for k in (r["notice"], r["target"]))
    if any("," in key or len(key) > 250 for key in keys):
        raise ValueError("DOI needs separate retrieval")
    ids = list(keys)
    for pos in range(0, len(ids), SIZE):
        yield ids[pos : pos + SIZE]


def validate(data, keys):
    r = json.loads(data)
    body = r["message"]
    rows = body["items"]
    if r["status"] != "ok" or body["total-results"] != len(rows):
        raise ValueError("incomplete response")
    got = {doi(x["DOI"]): x for x in rows}
    if len(got) != len(rows) or not got.keys() <= set(keys):
        raise ValueError("unexpected or duplicate identifiers")
    return got


def fetch(keys, path):
    u = BASE + urlencode(
        {
            "filter": ",".join("doi:" + k for k in keys),
            "rows": len(keys),
            "select": COLUMNS,
        }
    )
    for attempt in range(4):
        time.sleep(1.1)
        try:
            with urlopen(
                Request(
                    u,
                    headers={
                        "User-Agent": "SheetTrace/1.0 (https://github.com/todd866/SheetTrace-public)"
                    },
                ),
                timeout=60,
            ) as f:
                b = f.read(16_000_001)
            if len(b) > 16_000_000:
                raise ValueError("response too large")
            validate(b, keys)
            p = path.with_suffix(".part")
            p.write_bytes(b)
            p.replace(path)
            return
        except (HTTPError, URLError, TimeoutError) as e:
            status = getattr(e, "code", None)
            if attempt == 3 or status in (400, 403, 404, 422):
                raise
            delay = getattr(e, "headers", {}).get("Retry-After", "")
            wait = max(10 * 2**attempt, int(delay) if delay.isdigit() else 0)
            print("retry", status, wait, flush=True)
            time.sleep(wait)


def load(root, rows, *, download=False):
    folder = root / "separate-notices"
    if download:
        folder.mkdir(exist_ok=True)
    page_hashes = {}
    works = {}
    for i, keys in enumerate(blocks(rows)):
        label = sha256(("\n".join(keys) + "\n" + COLUMNS).encode()).hexdigest()
        p = folder / (label + ".json")
        if download and not p.exists():
            fetch(keys, p)
        data = p.read_bytes()
        page_hashes[label] = sha256(data).hexdigest()
        works.update(validate(data, keys))
        if download and i % 10 == 0:
            print(i + 1, len(works), flush=True)
    return works, page_hashes


if __name__ == "__main__":
    root = Path(sys.argv[1])
    counts, rs = frame(root.parent / "2026-12-24.csv")
    print(counts, len(rs), flush=True)
    docs, manifest = load(root, rs, download=True)
    print("done", len(docs), len(manifest), flush=True)
