"""Second count directly from archived fields, without the channel classifiers."""

import json
import sqlite3
import sys
from decimal import Decimal
from pathlib import Path


def check(root):
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE trial(k TEXT PRIMARY KEY, sponsor INT, posted INT);
    CREATE TABLE link(k TEXT, pub TEXT, kind TEXT);
    CREATE TABLE article(pub TEXT PRIMARY KEY, trial TEXT);
    CREATE TABLE analysis(k TEXT PRIMARY KEY, sign INT);
    """)
    for f in (root / "channels").glob("0*.json"):
        for x in json.loads(f.read_text())["page"]["studies"]:
            p = x["protocolSection"]
            if p["designModule"]["designInfo"].get("primaryPurpose") != "TREATMENT":
                continue
            k = p["identificationModule"]["nctId"]
            db.execute(
                "INSERT INTO trial VALUES(?,?,?)",
                (
                    k,
                    p["sponsorCollaboratorsModule"]["leadSponsor"]["class"]
                    == "INDUSTRY",
                    x["hasResults"],
                ),
            )
            db.executemany(
                "INSERT INTO link VALUES(?,?,?)",
                [
                    (k, r["pmid"], r["type"])
                    for r in p.get("referencesModule", {}).get("references", [])
                    if r.get("pmid")
                ],
            )
    for f in (root / "channel-pubmed").glob("*.json"):
        for pub, m in json.loads(f.read_text())["received"].items():
            ids = set(m["nct"] + m["abstract"])
            if (
                len(ids) == 1
                and not m["protocol"]
                and "Randomized Controlled Trial" in m["types"]
                and not {
                    "Retracted Publication",
                    "Clinical Trial Protocol",
                }.intersection(m["types"])
            ):
                db.execute("INSERT INTO article VALUES(?,?)", (pub, ids.pop()))
    for f in (root / "channel-primary").glob("*.json"):
        for k, ms in json.loads(f.read_text())["stats"].items():
            if len(ms) != 1 or len(ms[0]) != 1:
                continue
            raw = ms[0][0]["pValue"]
            if raw is None or raw.startswith(("<", ">", "≤", "≥")):
                continue
            v = Decimal(raw.lstrip("="))
            if v != Decimal(".05"):
                db.execute("INSERT INTO analysis VALUES(?,?)", (k, v < Decimal(".05")))
    db.executescript("""
    CREATE VIEW results AS
    SELECT trial.*, analysis.sign, max(article.pub IS NOT NULL) AS strict_hit,
      max(CASE WHEN kind IN ('RESULT','DERIVED') THEN 1 ELSE 0 END) AS candidate
    FROM trial LEFT JOIN link USING(k)
    LEFT JOIN article ON article.pub=link.pub AND trial.k=article.trial AND kind IN ('RESULT','DERIVED')
    LEFT JOIN analysis USING(k) GROUP BY trial.k;
    """)
    return list(
        db.execute(
            "SELECT sponsor,sign,count(*),sum(posted),sum(candidate),sum(strict_hit) FROM results GROUP BY sponsor,sign ORDER BY sponsor,sign"
        )
    )


if __name__ == "__main__":
    print(check(Path(sys.argv[1])))
