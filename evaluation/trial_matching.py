"""How sensitive is the direction of a citation difference to the choice of controls?"""

import json
import time
from hashlib import sha256
from urllib.parse import urlencode
from urllib.request import urlopen

from evaluation.channel_fetch import trial_id


def conditions(ids, folder, online=False):
    folder.mkdir(exist_ok=True)
    ids = sorted(ids)
    out = {}
    for i in range(0, len(ids), 100):
        part = ids[i : i + 100]
        url = "https://clinicaltrials.gov/api/v2/studies?" + urlencode(
            {
                "query.id": " OR ".join(part),
                "fields": "NCTId,ConditionsModule,ConditionBrowseModule,EnrollmentInfo",
                "pageSize": 100,
            }
        )
        f = folder / (sha256(url.encode()).hexdigest() + ".json")
        if not f.exists():
            if not online:
                raise ValueError("missing conditions")
            for j in range(4):
                try:
                    time.sleep(1 + 2 * j)
                    with urlopen(url, timeout=70) as r:
                        raw = r.read()
                    if sorted(map(trial_id, json.loads(raw)["studies"])) != part:
                        raise ValueError("bad IDs")
                    tmp = f.with_suffix(".part")
                    tmp.write_bytes(raw)
                    tmp.replace(f)
                    break
                except Exception as e:
                    if j == 3 or getattr(e, "code", 0) == 400:
                        raise
        studies = json.loads(f.read_bytes())["studies"]
        if sorted(map(trial_id, studies)) != part:
            raise ValueError("condition IDs differ")
        for x in studies:
            out[trial_id(x)] = x
    return out


def admissible(rows, topics, phase=True, caliper=2):
    # Pair without inspecting the citation counts. Maximise number, not fit.
    def specs(r):
        x = topics[r["id"]]
        mesh = {
            m["id"]
            for m in x.get("derivedSection", {})
            .get("conditionBrowseModule", {})
            .get("meshes", [])
            if m.get("id")
        }
        n = x["protocolSection"]["designModule"].get("enrollmentInfo", {})
        return mesh, n.get("count", 0) if n.get("type") == "ACTUAL" else 0

    have = {r["id"]: specs(r) for r in rows if r["start"]}
    adj = {}
    for a in sorted(rows, key=lambda r: r["id"]):
        if not a["start"] or not a["low"]:
            continue
        ma, na = have[a["id"]]
        edges = []
        for b in rows:
            if not b["start"] or b["low"] or a["control"][0] != b["control"][0]:
                continue
            if phase and a["control"][2] != b["control"][2]:
                continue
            mb, nb = have[b["id"]]
            dy = abs(a["start"] - b["start"])
            if (
                dy <= 1
                and ma & mb
                and min(na, nb) > 0
                and max(na, nb) <= caliper * min(na, nb)
            ):
                edges.append((dy, max(na, nb) / min(na, nb), b["id"]))
        adj[a["id"]] = [k for _, _, k in sorted(edges)]
    return adj


def envelope(adj, values):
    """Exact extrema over maximum-cardinality one-to-one assignments."""
    from scipy.optimize import linear_sum_assignment

    left = sorted(adj)
    right = sorted(set().union(*adj.values()))
    if not right:
        return {"pairs": 0, "wins": [0, 0], "excess": [0, 0]}
    bound = min(len(left), len(right))
    base = 2 * bound + 1

    def optimize(sign, margin):
        score = []
        for a in left:
            row = []
            for b in right:
                d = int(values[a] > values[b]) - int(margin and values[a] < values[b])
                row.append(base + sign * d if b in adj[a] else -1)
            score.append(row + [0] * len(left))
        ii, jj = linear_sum_assignment(score, maximize=True)
        assigned = [score[i][j] for i, j in zip(ii, jj) if score[i][j]]
        if any(x < 0 for x in assigned):
            raise AssertionError("ineligible pair")
        return len(assigned), sign * (sum(assigned) - base * len(assigned))

    results = [optimize(s, m) for m in [False, True] for s in [-1, 1]]
    if len({k for k, _ in results}) != 1:
        raise AssertionError("cardinality differs")
    return {
        "pairs": results[0][0],
        "wins": [x for _, x in results[:2]],
        "excess": [x for _, x in results[2:]],
    }


def matched(rows, topics):
    result = {}
    for label, phase, caliper in [
        ("strict", True, 2),
        ("size4", True, 4),
        ("no_phase", False, 2),
        ("both", False, 4),
    ]:
        adj = admissible(rows, topics, phase, caliper)
        result[label] = {
            tag: envelope(adj, {r["id"]: len(r["stages"].get(tag, ())) for r in rows})
            for tag in ("any", "review", "guide")
        }
    return result


if __name__ == "__main__":
    import sys
    from pathlib import Path

    from evaluation.trial_reach import replay

    folder = Path(sys.argv[1]) / "reach"
    rows = replay(folder)
    topics = conditions(
        [r["id"] for r in rows], folder / "topics", "--collect" in sys.argv
    )
    print(json.dumps(matched(rows, topics), sort_keys=True))
