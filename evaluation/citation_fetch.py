"""Cache open JATS articles for a PubMed citation screen, retaining failures."""

import gzip
import json
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from defusedxml import ElementTree as ET
from defusedxml.common import DefusedXmlException

LIMIT = 30_000_000
lock = threading.Lock()


def group(record):
    if set(record["types"]) & {"Guideline", "Practice Guideline"}:
        return "guidance"
    return "multiple" if len(record["seeds"]) > 1 else "other"


def sources(pmc):
    if not re.fullmatch(r"PMC[1-9][0-9]+", pmc):
        raise ValueError("invalid PMC identifier")
    return (
        f"https://pmc-oa-opendata.s3.amazonaws.com/{pmc}.1/{pmc}.1.xml",
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML",
    )


def validate(raw, pmid, record):
    root = ET.fromstring(raw)
    if root.tag != "article" or root.find("body") is None:
        raise ValueError("not a full article")
    ids = {}
    for x in root.findall("./front/article-meta/article-id"):
        ids.setdefault(x.get("pub-id-type"), set()).add((x.text or "").strip().lower())
    if {
        v.removeprefix("pmc") for v in ids.get("pmc", set()) | ids.get("pmcid", set())
    } != {record["pmc"][3:]}:
        raise ValueError("PMC mismatch")
    for key, value in (("pmid", str(pmid)), ("doi", record.get("doi"))):
        if value and key in ids and ids[key] != {value.lower()}:
            raise ValueError(f"{key} mismatch")
    if "pmid" not in ids and not (record.get("doi") and "doi" in ids):
        raise ValueError("no secondary identifier")
    return root


def retrieve(url):
    with lock:
        time.sleep(0.29)
    with urlopen(
        Request(
            url, headers={"User-Agent": "EvidenceDrift/1.0 publication metadata audit"}
        ),
        timeout=19,
    ) as res:
        raw = res.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("size limit")
        return raw


def one(folder, pmid, record, download=retrieve, *, edition=None):
    if not re.fullmatch(r"[1-9][0-9]*", str(pmid)):
        raise ValueError("invalid PMID")
    item = {"group": group(record), "pmc": record["pmc"], "attempts": []}
    if not record["pmc"]:
        return {**item, "status": "no_pmc"}
    path = folder / f"{pmid}.xml.gz"
    meta = folder / f"{pmid}.json"
    urls = sources(record["pmc"])
    if edition is not None:
        if type(edition) is not int or edition < 1:
            raise ValueError("invalid edition")
        urls = (urls[0].replace(".1", f".{edition}"),)
        item["edition"] = edition
    if path.exists() and meta.exists():
        state = json.loads(meta.read_text())
        raw = gzip.decompress(path.read_bytes())
        if sha256(raw).hexdigest() != state["sha256"] or state["url"] not in urls:
            raise ValueError("cache identity changed")
        validate(raw, pmid, record)
        return {**state, "group": group(record)}
    for url in urls:
        try:
            raw = download(url)
            validate(raw, pmid, record)
        except HTTPError as e:
            problem = f"HTTP {e.code}"
        except (URLError, OSError, ET.ParseError, DefusedXmlException, ValueError) as e:
            problem = str(e) if type(e) is ValueError else type(e).__name__
        else:
            item.update(url=url, sha256=sha256(raw).hexdigest(), status="matched")
            path.with_suffix(".part").write_bytes(gzip.compress(raw, mtime=0))
            path.with_suffix(".part").replace(path)
            meta.write_text(json.dumps(item, sort_keys=True))
            return item
        item["attempts"].append(problem)
    return {**item, "status": "unavailable"}


def main(folder):
    source = (folder / "screen.json").read_bytes()
    rows = json.loads(source)["reviews"]
    cache = folder / "open"
    cache.mkdir(exist_ok=True)
    ids = sorted(rows, key=lambda k: (group(rows[k]) == "other", int(k)))
    if not all(re.fullmatch(r"[1-9][0-9]*", k) for k in ids):
        raise ValueError("invalid PMID")
    results = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        for k, item in zip(
            ids, pool.map(lambda k: one(cache, k, rows[k]), ids), strict=True
        ):
            results[k] = item
            if (
                len(results) % 25 == 0
                or len(results) == len(ids)
                or group(rows[k]) != "other"
            ):
                print(len(results), k, item["status"], item["attempts"], flush=True)
                temp = folder / "coverage.tmp"
                temp.write_text(
                    json.dumps(
                        {"screen": sha256(source).hexdigest(), "records": results},
                        sort_keys=True,
                    )
                )
                temp.replace(folder / "coverage.json")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
