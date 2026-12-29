"""Fetch result-channel indicators from the ClinicalTrials.gov v2 public registry."""

import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

from defusedxml import ElementTree as ET

Q = "AREA[StudyType]INTERVENTIONAL AND AREA[OverallStatus]COMPLETED AND AREA[DesignAllocation]RANDOMIZED AND AREA[PrimaryCompletionDate]RANGE[01/01/2018, 12/31/2022]"
FIELDS = "NCTId,HasResults,PrimaryCompletionDate,StartDate,StudyFirstSubmitDate,StudyFirstPostDate,ResultsFirstPostDate,LeadSponsorClass,DesignModule,OverallStatus,ReferencesModule"


def collect(folder, online=False):
    folder.mkdir(exist_ok=True)
    token = None
    seen = set()
    total = None
    for i in range(150):
        params = {
            "query.term": Q,
            "countTotal": "true",
            "pageSize": 1000,
            "fields": FIELDS,
        }
        if token:
            params["pageToken"] = token
        url = "https://clinicaltrials.gov/api/v2/studies?" + urlencode(params)
        f = folder / f"{i:03}.json"
        h = hashlib.sha256(url.encode()).hexdigest()
        if not f.exists():
            if not online:
                raise ValueError("incomplete registry cache")
            for j in range(5):
                try:
                    time.sleep(1 + 3 * j)
                    with urlopen(url, timeout=90) as resp:
                        raw = resp.read()
                    page = json.loads(raw)
                    if not page["studies"]:
                        raise ValueError("empty page")
                    tmp = f.with_suffix(".part")
                    tmp.write_text(
                        json.dumps(
                            {
                                "request": h,
                                "response": hashlib.sha256(raw).hexdigest(),
                                "page": page,
                            }
                        )
                    )
                    tmp.replace(f)
                    break
                except Exception as e:
                    print(i, j, str(e)[:80], flush=True)
                    if j == 4:
                        raise
        obj = json.loads(f.read_text())
        if obj["request"] != h:
            raise ValueError("cache drift")
        page = obj["page"]
        if total is None:
            total = page["totalCount"]
        if "totalCount" in page and page["totalCount"] != total:
            raise ValueError("total drift")
        for x in page["studies"]:
            k = x["protocolSection"]["identificationModule"]["nctId"]
            if k in seen:
                raise ValueError("repeated trial")
            seen.add(k)
            yield x
        if i % 10 == 0:
            print(i, len(seen), total, file=sys.stderr, flush=True)
        token = page.get("nextPageToken")
        if not token:
            if total != len(seen):
                raise ValueError("incomplete frame")
            return
    raise ValueError("pagination limit")


def trial_id(x):
    return x["protocolSection"]["identificationModule"]["nctId"]


def treatment(x):
    return (
        x["protocolSection"]["designModule"]["designInfo"].get("primaryPurpose")
        == "TREATMENT"
    )


def references(x):
    out = {}
    for r in x["protocolSection"].get("referencesModule", {}).get("references", []):
        k = r.get("pmid", "")
        if re.fullmatch("[1-9][0-9]{0,9}", k):
            out.setdefault(r["type"], set()).add(k)
    return out


def candidates(x):
    r = references(x)
    return r.get("RESULT", set()) | r.get("DERIVED", set())


def parse_pubmed(raw):
    res = {}
    for r in ET.fromstring(raw).findall("./PubmedArticle"):
        k = r.findtext("MedlineCitation/PMID")
        if not k or k in res:
            raise ValueError("bad PubMed ID")
        a = r.find("MedlineCitation/Article")
        title = (
            "".join(a.find("ArticleTitle").itertext())
            if a.find("ArticleTitle") is not None
            else ""
        )

        def ids(txt):
            return sorted(set(re.findall(r"\bNCT[0-9]{8}\b", txt.upper())))

        res[k] = {
            "types": sorted(
                t.text
                for t in a.findall("PublicationTypeList/PublicationType")
                if t.text
            ),
            "nct": ids(" ".join(t.text or "" for t in a.findall(".//AccessionNumber"))),
            "abstract": ids(
                " ".join(
                    "".join(t.itertext()) for t in a.findall("./Abstract/AbstractText")
                )
            ),
            "protocol": bool(
                re.search(
                    r"\bprotocol\b|design and rationale|rationale and design",
                    title,
                    re.IGNORECASE,
                )
            ),
        }
    return res


def fetch_publications(items, folder, online=False):
    folder.mkdir(exist_ok=True)
    ids = sorted(set().union(*(candidates(x) for x in items if treatment(x))))
    print("candidate PMIDs", len(ids), file=sys.stderr, flush=True)
    result = {}
    for j in range(0, len(ids), 140):
        batch = ids[j : j + 140]
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?" + urlencode(
            {"db": "pubmed", "id": ",".join(batch), "retmode": "xml"}
        )
        f = folder / (hashlib.sha256(url.encode()).hexdigest() + ".json")
        if not f.exists():
            if not online:
                raise ValueError("incomplete PubMed cache")
            for attempt in range(4):
                try:
                    time.sleep(0.6 * 2**attempt)
                    with urlopen(url, timeout=80) as resp:
                        body = resp.read()
                    data = parse_pubmed(body)
                    if not data or not set(data) <= set(batch):
                        raise ValueError("unexpected response")
                    obj = {
                        "requested": batch,
                        "received": data,
                        "digest": hashlib.sha256(body).hexdigest(),
                    }
                    tmp = f.with_suffix(".part")
                    tmp.write_text(json.dumps(obj, sort_keys=True))
                    tmp.replace(f)
                    break
                except Exception as exc:
                    print(j, str(exc)[:100], flush=True)
                    if attempt == 3:
                        raise
        obj = json.loads(f.read_text())
        if obj["requested"] != batch or not set(obj["received"]) <= set(batch):
            raise ValueError("wrong PubMed batch")
        result.update(obj["received"])
        if j % 2800 == 0:
            print(j, len(result), file=sys.stderr, flush=True)
    return result


if __name__ == "__main__":
    root = Path(sys.argv[1])
    trials = list(collect(root / "channels", online=True))
    print(len(fetch_publications(trials, root / "channel-pubmed", online=True)))
