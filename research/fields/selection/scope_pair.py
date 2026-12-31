"""Paired retrieval outcomes under a token-preserving change in block boundaries."""
import sys
from itertools import chain
from scope_rank import Blocks, HCP, LABEL, QUESTIONS, rank


def locate(blocks):
    positive, caveat = set(), set()
    for i, block in enumerate(blocks):
        text = ' '.join(block)
        if any(s in text for s in ('at least 1 of the studied doses',
               'in each study at least one dose', 'at least one dose group of trintellix')):
            positive.add(i)
        if 'failed to show effectiveness' in text and 'two' in block:
            caveat.add(i)
    return positive, caveat


def outcomes(blocks):
    pos, neg = locate(blocks)
    if not pos or len(neg) != 1:
        raise ValueError('Recheck source anchors')
    for q in QUESTIONS:
        top = set(rank(blocks, q)[:3])
        yield ('both' if top & neg else 'positive') if top & pos else (
            'caveat' if top & neg else 'neither')


def audit(raw, source):
    parser = Blocks()
    parser.feed(raw.decode('utf8'))
    parser.close()
    blocks = parser.blocks
    pos, neg = locate(blocks)
    if (pos, neg) != {HCP: ({19,37},{21}), LABEL: ({531},{531})}[source]:
        raise ValueError('Source changed, re-review passage assignments')
    i = min(pos)
    if source == LABEL:
        b = blocks[i]
        cut = b.index('two', b.index('subgroup'))
        changed = blocks[:i]+[b[:cut], b[cut:]]+blocks[i+1:]
    else:
        j = min(neg)
        changed = blocks[:i]+[sum(blocks[i:j+1], ())]+blocks[j+1:]
    assert list(chain(*blocks)) == list(chain(*changed))
    print('original', *outcomes(blocks))
    print('changed ', *outcomes(changed))


if __name__ == '__main__':
    audit(sys.stdin.buffer.read(), {'hcp':HCP, 'label':LABEL}[sys.argv[1]])
