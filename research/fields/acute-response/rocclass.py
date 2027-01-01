"""Reconcile the candidate PMID set from the 2 January 2027 snapshot."""
from rocscreen import collect, triples, re, html
from hashlib import sha256
from collections import Counter

# Reason the proposed triple cannot be used, or route for source checking.
groups = {
    'comparator': """43090622 43046032 43110408 42478120 42890032 42862215
    43164657 41869737 42528655 42829281 43174326 42999401 42226556 41588847
    42299581 42167356 42118276 42629306 42714568 42786516 41660073 41505354
    41694921 43126916 42063732 42137824 41999401 40947711 41839653 41908249
    43173931 41519436""",
    'different sample or endpoint': """42833306 43047497 42769257 42107972 42059224
    43163121 41863249 42279291 41530692 41832286 42794981 41673964 41904503
    41897671 41499345 43071987""",
    'wrong quantity or parsing': """42538219 43080294 42634120 42366496 41847454
    42748960 42890555 42687984""",
    'source audit': '42006152 42426645 42008025 41975712'
}


def check(records):
    labels = [(k, name) for name, ids in groups.items() for k in ids.split()]
    assert len(labels) == len(dict(labels)) == 60
    assert sha256('\n'.join(sorted(records)).encode()).hexdigest() == (
        'b82b4d6f7a9b42c2aab7872f2bee576d974a061334a72cc4ac400b832723ed91')
    flags = Counter()
    shared = set()
    recovered = set()
    relabelled = set()
    for k, v in records.items():
        matches = list(triples(v[2]))
        for bad, _ in matches:
            if bad:
                flags[k] += 1
        s = ' '.join(html.unescape(re.sub('<[^>]*>', ' ', v[2])).lower().split())
        # Narrow check for one AUC label shared across a pair of scores.
        for m in re.finditer(r'\bauc\b[^.]{0,35}?\b0\.\d{2,4} for .{1,115}?\band (0\.\d{2,4}) for ', s):
            if 'sensitivity' in s and 'specificity' in s:
                shared.add(k)
                expanded = s[:m.start(1)] + 'auc ' + s[m.start(1):]
                for bad, span in triples(expanded):
                    if 'auc ' + m[1] + ' for ' in span:
                        relabelled.add(k)
                        if bad:
                            recovered.add(k)
    assert set(flags) == set(dict(labels)) and sum(flags.values()) == 68
    print('Second label yielded a triple', len(relabelled), 'alarms', sorted(recovered))
    print(Counter(dict(labels).values()))
    print('Shared label candidates', len(shared), 'also flagged', len(shared & flags.keys()))


if __name__ == '__main__':
    check(collect())
