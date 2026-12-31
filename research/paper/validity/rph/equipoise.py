"""Audit the three RESET-ASDH records without conflating screening and enrolment."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path


def compatible_totals(failures, logged, target):
    """Smallest denominator permitting target success with fixed known failures."""
    if not 0 <= failures <= logged or not 0 <= target < 1:
        raise ValueError("invalid gate counts or target")
    a, b = target.as_integer_ratio()
    return max(logged, (failures * b + b - a - 1) // (b - a))


def require(condition, label):
    if not condition:
        raise ValueError(label)


def body(path):
    return " ".join("".join(ET.parse(path).find("body").itertext()).split())


def audit(folder):
    record = json.loads((folder / "NCT04648436.json").read_text())["protocolSection"]
    require(record["identificationModule"]["nctId"] == "NCT04648436", "registry ID")
    require(record["statusModule"]["overallStatus"] == "WITHDRAWN", "status")
    require(record["designModule"]["enrollmentInfo"] == dict(count=0, type="ACTUAL"), "enrolment")
    require("responsible neurosurgeon is uncertain" in record["eligibilityModule"]["eligibilityCriteria"], "individual gate")
    protocol = body(folder / "PMC8962939.1.xml")
    for phrase in ["only patients for whom the treating neurosurgeon is in equipoise",
                   "insufficient certainty based on evidence", "approximately 85% of cases",
                   "approximately 50% of screened patients", "300 patients will be included"]:
        require(phrase in protocol, phrase)
    report = folder / "PMC11342112.1.xml"
    require("broadly interpreted as individual uncertainty" in body(report), "interpretation")
    rows = ET.parse(report).findall(".//table-wrap//tbody/tr")
    reasons = ["Lack of clinical equipoise", "Patient/family refusal to participate",
               "Neurological deterioration", "Too busy/forgotten to include"]
    require([row[0].text for row in rows] == reasons, "reason labels")
    counts = [int(re.fullmatch(r"(\d+) \(\d+%\)", row[1].text)[1]) for row in rows]
    require(counts == [29, 8, 2, 3], "reason counts")
    n = sum(counts)
    require(f"{counts[0]}/{n}" in body(report), "denominator")
    return dict(logged_nonparticipants=n, reasons=dict(zip(reasons, counts)),
                actual_enrolment=0, planned_enrolment=300,
                hypothetical_minimum_common_denominator=compatible_totals(counts[0], n, Fraction(85, 100)))


if __name__ == "__main__":
    print(json.dumps(audit(Path(sys.argv[1])), indent=2))
