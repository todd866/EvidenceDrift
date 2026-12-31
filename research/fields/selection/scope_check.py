"""A retrieval fixture for the US Trintellix clinical-data page, studies 1–6.
Tokens identify reviewed passages, not trial IDs or automated text matches.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    source: str
    scope: str
    positive: int
    unsuccessful: int


HCP = 'https://www.trintellixhcp.com/clinical-data'
LABEL = 'https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cb1e9df4-dd74-4073-9d78-bb55593dd000'
QUOTE = Passage(HCP, 'studies1-6', 6, 0)
SUMMARY = Passage(HCP, 'studies1-6', 6, 0)
CAVEAT = Passage(HCP, 'additional-US-5mg', 0, 2)
TABLE = Passage(LABEL, 'studies1-6', 6, 0)
TEXT = Passage(LABEL, 'additional-US-5mg', 0, 2)


def coverage(passages, required):
    """Count disjoint, manually reconciled study groups once within one question."""
    groups = {}
    for p in passages:
        counts = (p.positive, p.unsuccessful)
        if p.scope not in required or groups.setdefault(p.scope, counts) != counts:
            raise ValueError('Unexpected or conflicting scope')
    return (sum(x for x,y in groups.values()), sum(y for x,y in groups.values()),
            required.difference(groups))


if __name__ == '__main__':
    both = {QUOTE.scope, CAVEAT.scope}
    assert coverage([QUOTE], both) == (6,0,{CAVEAT.scope})
    assert coverage([QUOTE, SUMMARY, TABLE], both) == coverage([QUOTE], both)
    assert coverage([SUMMARY, CAVEAT], both) == coverage([TABLE, TEXT], both) == (6,2,set())
    assert coverage([QUOTE, SUMMARY, CAVEAT, TABLE, TEXT], both) == (6,2,set())
    try:
        coverage([QUOTE, Passage(HCP, QUOTE.scope, 5, 1)], both)
    except ValueError:
        pass
    else:
        raise AssertionError('Conflicting counts accepted')
    print('Quote alone misses the 5 mg caveat. Both complete sources retain it.')
