"""Candidate text screen for model choice using validation performance."""

from pathlib import Path
import re, sys, hashlib
from xml.etree import ElementTree as ET


def flags(root):
    for i, p in enumerate(root.findall(".//body//p")):
        t = " ".join("".join(p.itertext()).split())
        for sent in re.split(r"(?<=[.!?])\s+", t):
            s = sent.lower().replace("‐", "-").replace("–", "-")
            if len(s) > 650:
                continue
            if not re.search(
                r"(?<!cross-)(?<!cross )\b(?:validation|test|testing|external) (?:data ?sets?|sets?|cohorts?)\b",
                s,
            ):
                continue
            if not re.search(r"c[- ]?index|concordance ind(?:ex|ices)", s):
                continue
            if not re.search(
                r"best|highest|largest|greatest|maximi[sz]|optimal|average|mean", s
            ):
                continue
            if not re.search(
                r"select|chos|choos|identif|determin|prioriti|retain|adopt", s
            ):
                continue
            yield i, sent


import time, urllib.request as u

query = '(TITLE_ABS:cancer OR TITLE_ABS:carcinoma OR TITLE_ABS:tumor) AND "101" AND "CoxBoost" AND "C-index" AND OPEN_ACCESS:Y AND FIRST_PDATE:[2026-01-01 TO 2026-12-31]'
# Europe PMC search snapshot. One row per unique PMCID.
ids = """12764181 12769604 12779930 12781864 12782153 12784693 12788691 12789243 12813002 12813880
12823722 12825426 12832729 12833443 12841470 12847018 12847304 12855401 12860642 12868606
12876249 12876523 12884624 12885896 12885916 12888741 12891266 12891315 12894567 12901417
12905587 12910786 12910798 12914921 12917040 12921313 12927601 12929672 12930515 12946077
12953194 12953441 12953790 12957502 12962909 12967935 12968909 12968932 12979556 12983702
12988925 12990499 12992800 12993384 13006634 13018533 13038716 13048966 13057107 13057159
13058582 13059881 13065496 13067182 13079049 13082755 13084340 13090739 13092802 13096513
13096639 13101573 13104449 13105694 13106545 13122775 13125642 13130406 13132838 13137909
13140991 13141311 13158725 13161380 13171712 13184218 13185775 13187096 13188360 13189447
13190655 13190668 13190814 13191011 13191037 13195000 13199582 13199849 13201052 13202878
13217476 13233459 13238579 13265194 13265210 13267716 13272346 13275962 13277052 13282777
13289783 13292183 13294073 13305523 13307427 13311190 13316642 13323226 13324192 13334209
13338203 13347180 13349939 13355039 13355378 13356865 13357056 13376262 13380754 13381481
13381519 13383869 13388751 13391747 13393646 13396318 13397735 13430809 13436091 13439775
13442796 13445574 13449349 13452219 13455216 13458499 13461941 13463045 13472987 13481657
13489848 13509514 13522744 13524518 13524914 13534880 13539714 13542500 13543521 13543803
13546800 13547990 13548672 13555595 13559651 13560452 13565779 13576295 13579322 13579852
13579860 13582626 13584473 13593893 13597781 13608098 13618224 13627849 13631987 13635359
13638666 13656941 13678086 13683456 13686788 13695935 13712227 13713810 13719984 13720667
13725990 13728806 13732819 13741081 13747741 13751823 13752322 13754586 13756921 13766663
13772269 13773281 13778124 13786714 13791574 13794329 13798646 13798813 13799566 13811264
13817371 13832123 13834593 13834602 13835415 13856621 13875966 13886426 13889441 13889761
13891282 13893810 13894752 13896068 13898179 13898671 13911694 13913497 13915846 13919423""".split()


def load(k):
    if len(sys.argv) > 1:
        return (Path(sys.argv[1]) / (k + ".xml")).read_bytes()
    for url in [
        f"https://pmc-oa-opendata.s3.amazonaws.com/{k}.1/{k}.1.xml",
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/{k}/fullTextXML",
    ]:
        time.sleep(0.3)
        try:
            z = u.urlopen(url, timeout=30).read()
            if ET.fromstring(z).find("body") is not None:
                return z
        except (OSError, ET.ParseError):
            continue
    raise ValueError(k)


reviewed = set(
    [
        12813880,
        12868606,
        12884624,
        12917040,
        12946077,
        12988925,
        12992800,
        13132838,
        13158725,
        13202878,
        13461941,
        13543803,
        13560452,
        13579322,
        13579852,
        13638666,
        13719984,
        13773281,
        13889761,
        13896068,
    ]
)


def run():
    digest = hashlib.sha256()
    found = {}
    assert len(set(ids)) == len(ids) == 230
    for i in ids:
        k = "PMC" + i
        data = load(k)
        r = ET.fromstring(data)
        assert r.find("body") is not None
        identifiers = [p.text for p in r.findall(".//article-id")]
        assert i in identifiers or k in identifiers
        digest.update(hashlib.sha256(data).digest())
        hits = list(flags(r))
        if hits:
            found[k] = [j for j, s in hits]
            print(k, found[k])
    assert all("PMC" + str(i) in found for i in reviewed)
    print(len(reviewed), "reviewed examples")
    print(
        "articles, matching articles, fragments",
        len(ids),
        len(found),
        sum(map(len, found.values())),
    )
    print("source digest", digest.hexdigest())
    if (
        digest.hexdigest()
        != "f4ff15c7d1d7bf565cffca3038f4aee8af5e9fb04b0e86b763e43a938b35a69d"
    ):
        raise ValueError("Snapshot mismatch. Check source revisions.")


if __name__ == "__main__":
    run()
