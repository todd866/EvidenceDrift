"""Loss of information from retaining only a composite trauma recommendation.

One cohort, three nested decision questions. Emit no patient records.
The only unit enumerated is a possible allocation of aggregate severe counts.
"""
import json
from itertools import groupby

from judgement import BOTH, EXTRA, HIGH, LOW, MODEL, app
from routing import Split, best_expected

VOLUME = HIGH.volume + LOW.volume
SEVERE = HIGH.severe
SIZES = (BOTH, MODEL-BOTH, EXTRA, LOW.size)


def world(k, x):
    """Both, model only, clinician only, neither. Fixed all-cause destination counts.

    This is a constructive extension for ALL count pairs used in the envelope.
    Assign the nine severe lower destinations to any available cells, filling
    both first. The other severe cases go higher. The routing margins by flag
    are illustrative and fixed even between different possible worlds.
    """
    counts = (x, SEVERE-k-x, k, 0)
    if any(not 0 <= a <= b for a,b in zip(counts,SIZES)):
        raise ValueError("incompatible cell")
    high = (90, HIGH.volume-90-EXTRA, EXTRA, LOW.volume)
    missed = HIGH.missed
    rows = []
    for n, routed, severe in zip(SIZES, high, counts):
        miss = min(missed, severe, n-routed)
        yes = severe-miss
        rows.append(Split(yes, routed-yes, miss, n-routed-miss))
        missed -= miss
    if missed:
        raise ValueError("infeasible lower destinations")
    return tuple(rows)


def projection(rows):
    """Observable counts held invariant across the constructed completions."""
    return {
        "model_positive": rows[0].size+rows[1].size,
        "clinician_positive": rows[0].size+rows[2].size,
        "app_high": list(map(sum,zip(*(r.values() for r in rows[:3])))),
        "app_low": list(rows[3].values()),
    }


def yield_at(k, x):
    return best_expected([r.cell() for r in world(k, x)], VOLUME)


def envelope(k):
    """For this number of severe additions, when could separated flags suffice?"""
    scores = [(x, yield_at(k,x)) for x in range(SEVERE-k+1)]
    runs = []
    for meets, segment in groupby(scores, lambda item: item[1] >= HIGH.yes+LOW.yes):
        block = list(segment)
        runs.append({"both_severe": [block[0][0], block[-1][0]], "reaches_observed": meets})
    return {
        "added_severe": k,
        "best_expected_range": [str(op(v for _,v in scores)) for op in (min,max)],
        "intervals": runs,
    }


def graph():
    return {
        "cohort": "PMC10074221.Table3.linked",
        "source": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10074221/",
        "counts": projection(world(0,0)),
        "scope": "Printed linked counts and OR logic, ISS >=16, no clinical benefit inference.",
        "fixed_high_routes": VOLUME,
        "assumptions": [
            "Clinician positive count 191 taken literally despite displayed rate.",
            "Uniform selection within flag cells, unrestricted allocation between cells.",
            "Within-sample ranking uses eventual outcomes. Optimistic expectation only.",
        ],
        "given_composite": app(),
        "given_separate_flags": [envelope(k) for k in range(EXTRA+1)],
        "queries": [
            {"target": "additional severe cases recommended", "requires": ["added_severe"],
             "proof": "Learning.sharpRange"},
            {"target": "compare positive-first binary rules at 415 slots",
             "requires": ["added_severe >= 3"], "proof": "Learning.exchange"},
            {"target": "can optimal flag allocation match 51 in expectation at 253 slots",
             "sufficient_counts": ["added_severe", "both_severe"],
             "proof_at_three": "Learning.boundary"},
            {"target": "would changing teaching change the decision",
             "unresolved_by": "unperturbed agreement", "proof": "Learning.noDecoder"},
        ],
    }


if __name__ == "__main__":
    print(json.dumps(graph(), indent=2))
