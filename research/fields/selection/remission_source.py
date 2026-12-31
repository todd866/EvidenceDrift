"""Verify the reported numbers against Europe PMC JATS before interpreting the audit."""
from xml.etree import ElementTree
import sys


def check(raw):
    root = ElementTree.fromstring(raw)
    def norm(tag):
        return ' '.join(''.join(tag.itertext()).split())
    assert root.findtext(".//article-id[@pub-id-type='pmid']") == '30147321'
    body = norm(root.find('body'))
    methods = body.lower()
    table = norm(root.find('.//table-wrap'))
    assert 'N=241' in table
    for phrase in ['208 (79.7%) patients completed', 'per protocol set (n=219 patients)',
                   'functional remission rate was 59.2%', '61.7% of patients had achieved remission',
                   '48.1% of patients achieved depression and functional remission']:
        assert phrase in body, phrase
    assert 'completed all five assessment visits' in methods
    assert 'last observation carried forward' in methods
    print('PMC6097511 Table 1, analysis definitions and Results verified')


if __name__ == '__main__':
    check(sys.stdin.buffer.read())
