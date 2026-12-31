"""Live lexical retrieval audit. Run on the public HCP or label page piped to stdin."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
from math import log
import re
import sys
from scope_check import HCP, LABEL

QUESTIONS = [
    'What is the evidence for short term efficacy of Trintellix?',
    'How effective was vortioxetine for depression in clinical trials?',
    'What did randomized studies of Trintellix show versus placebo?',
    'How many short term studies showed superiority over placebo?',
    'Did any studies fail to show effectiveness?',
    'Which US trials failed at the 5 mg dose?',
]


class Blocks(HTMLParser):
    tags = {'p','li','h1','h2','h3','h4','h5','h6','blockquote'}

    def __init__(self):
        super().__init__()
        self.blocks, self.buf, self.active = [], [], False

    def flush(self):
        words = tuple(re.findall('[a-z0-9]+', ''.join(self.buf).lower()))
        if words:
            self.blocks.append(words)
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if tag in self.tags:
            self.flush()
            self.active = True

    def handle_data(self, data):
        if self.active:
            self.buf.append(data)

    def handle_endtag(self, tag):
        if tag in self.tags:
            self.flush()
            self.active = False


def rank(blocks, query):
    terms = sorted(set(re.findall('[a-z0-9]+', query.lower())))
    n = len(blocks)
    avg = sum(map(len, blocks))/n
    df = Counter(t for block in blocks for t in set(block))
    def score(block):
        counts = Counter(block)
        return sum(log((n+1)/(df[t]+.5))*counts[t]*2.2 /
                   (counts[t]+1.2*(.25+.75*len(block)/avg)) for t in terms)
    scores = list(map(score, blocks))
    return sorted((i for i in range(n) if scores[i]>0), key=lambda i:-scores[i])


def audit(raw, source):
    parser = Blocks()
    parser.feed(raw.decode('utf8'))
    parser.close()
    blocks = parser.blocks
    anchor = {HCP: "two additional us studies", LABEL: "two studies of the 5 mg dose"}[source]
    hits = {i for i,b in enumerate(blocks)
            if anchor in ' '.join(b) and 'failed to show effectiveness' in ' '.join(b)}
    if not hits:
        raise ValueError('Missing qualification anchor. Inspect source or parser.')
    print(source, len(blocks), sha256(repr(blocks).encode()).hexdigest(), sorted(hits))
    for q in QUESTIONS:
        order = rank(blocks,q)
        first = next((j+1 for j,i in enumerate(order) if i in hits), None)
        window = {k for i in order[:3] for k in (i-1,i,i+1) if 0<=k<len(blocks)}
        print(first, bool(hits & set(order[:3])), bool(hits & window),
              bool(hits & set(order[:len(window)])), len(window), q)


if __name__ == '__main__':
    audit(sys.stdin.buffer.read(), {"hcp": HCP, "label": LABEL}[sys.argv[1]])
