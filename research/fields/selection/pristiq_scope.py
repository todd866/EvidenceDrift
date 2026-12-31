"""Paired transfer audit on DailyMed PRISTIQ, with and without definition lists."""
from collections import Counter
from hashlib import sha256
from itertools import chain
import sys
from scope_offset import retrieve
from scope_rank import Blocks, QUESTIONS

URL = 'https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0f43610c-f290-46ea-d186-4f998ed99fce'
QUERIES = [q.replace('Trintellix','Pristiq').replace('vortioxetine','desvenlafaxine')
           for q in QUESTIONS[:4]] + [
    'Does increasing Pristiq from 50 mg to 100 mg improve depression?',
    'Do higher doses of desvenlafaxine have additional benefit?']
POS = ['doses of 50 mg to 400 mg per day were shown to be effective',
       'pristiq showed superiority over placebo']
NEG = ['no additional benefit was demonstrated at doses greater than 50 mg per day',
       'there was no suggestion of a greater effect with the higher dose',
       'no evidence that doses greater than 50 mg per day confer any additional benefit']


class Definitions(Blocks):
    tags = Blocks.tags | {'dd'}


def spans(words, phrases):
    for phrase in phrases:
        tokens = tuple(phrase.split())
        starts = [i for i,w in enumerate(words) if w == tokens[0] and words[i:i+len(tokens)] == tokens]
        if len(starts) != 1:
            raise ValueError((phrase, starts))
        yield set(range(starts[0], starts[0]+len(tokens)))


def audit(raw, expanded):
    parser = Definitions() if expanded else Blocks()
    parser.feed(raw.decode('utf8'))
    parser.close()
    words = tuple(chain.from_iterable(parser.blocks))
    pos = list(spans(words, POS))
    neg = list(spans(words, NEG if expanded else NEG[:2]))
    counts = [Counter() for _ in QUERIES]
    for offset in range(80):
        for row, taken in zip(counts, retrieve(words,80,offset,240,QUERIES)):
            row[2*any(s <= taken for s in pos)+any(s <= taken for s in neg)] += 1
            if expanded and neg[2] <= taken:
                row['highlight'] += 1
    print('dd',expanded,len(words),sha256(repr(words).encode()).hexdigest())
    for row in counts:
        print(*(row[k] for k in (2,1,3,0,'highlight')))


if __name__ == '__main__':
    raw = sys.stdin.buffer.read()
    for expanded in (False,True):
        audit(raw,expanded)
