"""Audit MED abstracts by first indexing date. Keep caches and receipts local."""

import gzip
import json
import re
import sys
import time
from collections import Counter
from datetime import date, timedelta
from hashlib import sha256
from html import unescape
from pathlib import Path
from urllib import parse, request
from xml.sax.saxutils import escape

from evaluation.interval_claims import certificate, scan

QUERY = (
    'SRC:MED AND FIRST_IDATE:[2025-01-01 TO 2025-12-31] AND PUB_TYPE:"Meta-Analysis"'
)
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
FIELDS = (
    "id",
    "source",
    "doi",
    "pmcid",
    "journalTitle",
    "journalInfo",
    "firstIndexDate",
    "firstPublicationDate",
    "title",
    "pubTypeList",
    "abstractText",
    "isOpenAccess",
    "hasFullText",
    "hasPMC",
    "hasReferences",
    "hasLabsLinks",
    "hasTMAccessionNumbers",
    "inEPMC",
    "inPMC",
    "isRetracted",
)


def fetch_page(cursor, query=QUERY, result_type="core", page_size=250):
    url = API + parse.urlencode(
        {
            "query": query,
            "pageSize": page_size,
            "cursorMark": cursor,
            "resultType": result_type,
            "format": "json",
        }
    )
    for attempt in range(5):
        try:
            time.sleep(0.5 * 2**attempt)
            with request.urlopen(
                request.Request(
                    url,
                    headers={
                        "User-Agent": "LeanScience/1.0 publication metadata audit",
                        "Accept-Encoding": "gzip",
                    },
                ),
                timeout=75,
            ) as response:
                body = response.read()
                if response.headers.get("Content-Encoding") == "gzip":
                    body = gzip.decompress(body)
            page = json.loads(body)
            hits = page["resultList"]["result"]
            return {
                "query": query,
                "cursor": cursor,
                "next": page.get("nextCursorMark"),
                "total": page["hitCount"],
                "received": int(time.time()),
                "sha256": sha256(body).hexdigest(),
                "hits": [{k: r[k] for k in FIELDS if k in r} for r in hits],
            }
        except Exception as e:
            print("retry", attempt, str(e)[:150], flush=True)
            if attempt == 4:
                raise


def records(folder, online=False, *, allow_short=False):
    folder.mkdir(exist_ok=True, parents=True)
    cursor = "*"
    seen = set()
    total = None
    for i in range(1000):
        path = folder / f"page-{i:04}.json.gz"
        if path.exists():
            page = json.loads(gzip.decompress(path.read_bytes()))
        else:
            if not online:
                raise ValueError("incomplete snapshot")
            page = fetch_page(cursor)
            tmp = path.with_suffix(".part")
            tmp.write_bytes(
                gzip.compress(json.dumps(page, sort_keys=True).encode(), mtime=0)
            )
            tmp.replace(path)
        if total is None:
            total = page["total"]
        if (page["query"], page["cursor"], page["total"]) != (
            QUERY,
            cursor,
            total,
        ) or (not page["hits"] and not allow_short):
            raise ValueError((i, "frame changed"))
        if not page["hits"]:
            return
        for r in page["hits"]:
            if (
                r["id"] in seen
                or r["source"] != "MED"
                or not r["id"].isdigit()
                or not r["firstIndexDate"].startswith("2025-")
            ):
                raise ValueError((i, r["id"], "bad record"))
            seen.add(r["id"])
            yield r
        if i % 5 == 0 or len(seen) == total:
            print(len(seen), total, flush=True)
        if len(seen) > total:
            raise ValueError("too many records")
        if len(seen) == total:
            return
        if not page["next"] or page["next"] == cursor:
            raise ValueError("cursor stalled")
        cursor = page["next"]
    raise ValueError("too many pages")


def extract(record):
    raw = record.get("abstractText") or ""
    text = re.sub(
        r"</?(?:i|b|u|sub|sup|em|strong|italic|bold)\s*>", "", raw, flags=re.IGNORECASE
    )
    text = unescape(re.sub(r"<[A-Za-z/][^>]*>", " ", text))
    pmid = record["id"]
    xml = f'<article><front><article-meta><article-id pub-id-type="pmid">{pmid}</article-id><abstract><p>{escape(text)}</p></abstract></article-meta></front></article>'
    rows = scan(xml.encode())[2]
    for row in rows:
        row["digest"] = sha256(raw.encode()).hexdigest()
        row["section"] = "abstractText"
    return rows


def audit(items, out):
    counts = Counter()
    rows = []
    manifest = sha256()
    for r in items:
        counts["records"] += 1
        raw = r.get("abstractText") or ""
        manifest.update(f"{r['id']}\t{sha256(raw.encode()).hexdigest()}\n".encode())
        if not raw.strip():
            continue
        counts["abstracts"] += 1
        hits = extract(r)
        counts["matched"] += bool(hits)
        counts["paired"] += any(h["p"] for h in hits)
        tags = {tag for h in hits for tag in h["flags"]}
        counts["flagged"] += bool(tags)
        counts.update(tags)
        rows.extend(hits)
    proofs = [certificate(h, t, i) for i, h in enumerate(rows) for t in h["flags"]]
    summary = {
        "query": QUERY,
        "manifest": manifest.hexdigest(),
        "papers": dict(counts),
        "statements": len(rows),
        "distinct_in_paper": len(
            {(h["pmid"], h["metric"], h["values"], h["p"]) for h in rows}
        ),
        "paired": sum(bool(h["p"]) for h in rows),
        "flagged": sum(bool(h["flags"]) for h in rows),
        "proofs": len(proofs),
    }
    out.mkdir(exist_ok=True, parents=True)
    (out / "Intervals.lean").write_text("\n".join(proofs) + "\n")
    (out / "receipts.json").write_text(json.dumps(rows, sort_keys=True))
    (out / "summary.json").write_text(
        json.dumps(summary, sort_keys=True, indent=2) + "\n"
    )
    return summary


def weeks(folder, online=False):
    folder.mkdir(parents=True, exist_ok=True)
    ids = set()

    def collect(day, end, child=False):
        q = QUERY.replace("2025-01-01 TO 2025-12-31", f"{day} TO {end}")
        path = folder / (f"{day}-{end}.json" if child else f"{day}.json")
        if not path.exists():
            if not online:
                raise ValueError("missing week")
            page = fetch_page("*", q, "idlist", 1000)
            tmp = path.with_suffix(".part")
            tmp.write_text(json.dumps(page))
            tmp.replace(path)
        page = json.loads(path.read_text())
        if page["query"] != q:
            raise ValueError("wrong period")
        if page["total"] > 1000 and day < end:
            mid = day + timedelta(days=(end - day).days // 2)
            before = len(ids)
            collect(day, mid, True)
            collect(mid + timedelta(days=1), end, True)
            if len(ids) - before != page["total"]:
                raise ValueError("partition totals differ")
            return
        these = {
            r["id"] for r in page["hits"] if r["source"] == "MED" and r["id"].isdigit()
        }
        if (
            len(these) != page["total"]
            or ids & these
            or len(these) != len(page["hits"])
        ):
            raise ValueError((day, len(these), page["total"]))
        ids.update(these)

    day = date(2025, 1, 1)
    while day.year == 2025:
        end = min(day + timedelta(days=6), date(2025, 12, 31))
        collect(day, end)
        day = end + timedelta(days=1)
    return ids


def reconcile(root, online=False):
    year = {r["id"]: r for r in records(root / "epmc", online, allow_short=True)}
    ids = weeks(root / "weeks", online)
    if year.keys() - ids:
        raise ValueError("check out-of-frame records")
    missing = sorted(ids - year.keys())
    print("annual cursor missing", len(missing))
    for pmid in missing:
        path = root / "weeks" / f"repair-{pmid}.json"
        query = QUERY + " AND EXT_ID:" + pmid
        if not path.exists():
            if not online:
                raise ValueError("missing repair")
            result = fetch_page("*", query)
            path.write_text(json.dumps(result))
        page = json.loads(path.read_text())
        (r,) = page["hits"]
        if (
            page["query"] != query
            or page["total"] != 1
            or r["id"] != pmid
            or r["source"] != "MED"
            or not r["firstIndexDate"].startswith("2025-")
        ):
            raise ValueError("wrong repair")
        year[pmid] = r
    return [year[k] for k in sorted(ids)]


if __name__ == "__main__":
    root = Path(sys.argv[1])
    print(audit(reconcile(root, online="--fetch" in sys.argv[2:]), root))
