"""Study 4415. Match the public results to the sponsor's synopsis, pp. 4–5."""
import json
import sys
from decimal import Decimal
from urllib.request import urlopen

trial = "NCT00824291"
if len(sys.argv) > 1:
    with open(sys.argv[1]) as stream:
        study = json.load(stream)
else:
    with urlopen("https://clinicaltrials.gov/api/v2/studies/" + trial, timeout=20) as stream:
        study = json.load(stream)
protocol, results = study["protocolSection"], study["resultsSection"]
assert protocol["identificationModule"]["orgStudyIdInfo"]["id"] == "3151A1-4415"
assert protocol["identificationModule"]["nctId"] == trial
assert protocol["designModule"]["enrollmentInfo"]["count"] == 437
flow = results["participantFlowModule"]
assert [g["title"] for g in flow["groups"]] == ["DVS SR 50 mg", "Placebo"]
counts = {m["type"]: {a["groupId"]: int(a["numSubjects"]) for a in m["achievements"]}
          for m in flow["periods"][0]["milestones"]}
assert counts["STARTED"] == {"FG000": 285, "FG001": 142}
assert counts["COMPLETED"] == {"FG000": 231, "FG001": 107}
# Model order LOCF, observed cases, repeated measures. P in thousandths.
# Estimates in hundredths, positive favours drug. Manually transcribed.
rows = {
    "ITT": ([(212, 2), (201, 6), (200, 5)], [(133, 67), (144, 60), (138, 61)]),
    "HAM-D >=20": ([(258, 2), (217, 19), (227, 10)], [(206, 17), (204, 29), (206, 19)]),
}
measures = results["outcomeMeasuresModule"]["outcomeMeasures"]
for i, label in enumerate(["Hamilton Depression Scale", "Sheehan Disability Scale"]):
    item, = [m for m in measures if label in m["title"] and "Week 12" in m["title"]]
    assert item["type"] == ("PRIMARY", "SECONDARY")[i] and "LOCF" in item["populationDescription"]
    analysis, = item["analyses"]
    assert (Decimal(analysis["paramValue"])*100, Decimal(analysis["pValue"])*1000) == rows["ITT"][i][0]
    print(label, analysis["ciLowerLimit"], analysis["ciUpperLimit"])
for name, (symptoms, function) in rows.items():
    passes = [p < 50 and q < 50 for (_, p), (_, q) in zip(symptoms, function, strict=True)]
    assert passes == [name != "ITT"] * 3
    print(name, passes)
assert any(x.get("pmid") == "29140227" for x in protocol["referencesModule"]["references"])
