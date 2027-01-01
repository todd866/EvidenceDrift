"""Run beside cebctime.py. --extract writes only derived fields to stdout.
--papers reads those fields from stdin. No arguments runs both steps."""
from collections import Counter, defaultdict
import json
import re
import sys
import time
from urllib.parse import urlencode, quote
from urllib.request import urlopen


def extract(fetch, topic, clean):
    cards = fetch(topic).split('<h2 class="program-card__title"')[1:]
    urls = dict.fromkeys(re.search(r'href="([^"]+)"', x)[1] for x in cards
                         if 'scientific-rating__rating--rating-1">1<' in x)
    assert len(urls) == 9
    data = []
    for url in urls:
        blocks = {}
        articles = re.findall('<article class="mb-5">(.*?)</article>', fetch(url), re.S)
        for row in dict.fromkeys(clean(x) for x in articles if 'Type of Study:' in x):
            block = row.split('Sample:')[1].split('Summary:')[0]
            group = blocks.setdefault(block, len(blocks))
            doi = re.search(r'10\.\d{4,9}/\S+', row.split('Type of Study:')[0])
            field = block.split('Participants:')[1].split('Race/Ethnicity')[0]
            number = re.search(r'\d+', field.replace(',', ''))
            data.append([url.split('/')[-2], group, doi[0].lower() if doi else '',
                         number[0] if number else ''])
    assert len(data) == 77
    return data


def request(url):
    with urlopen(url, timeout=50) as stream:
        return json.load(stream)


def lookup(dois):
    records = {}
    for i in range(0, len(dois), 12):
        query = ' OR '.join('DOI:"'+d+'"' for d in dois[i:i+12])
        url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urlencode(
            dict(query=query, format='json', resultType='core', pageSize=100))
        for rec in request(url)['resultList']['result']:
            d = rec.get('doi', '').lower()
            if d in dois and (d not in records or rec['source'] == 'MED'):
                records[d] = rec
    for d in dois:
        if d not in records:
            time.sleep(.5)
            rec = request('https://api.crossref.org/works/'+quote(d, safe='/'))['message']
            assert rec['DOI'].lower() == d
            records[d] = {'abstractText': rec.get('abstract', '')}
    return records


def audit(data, records):
    groups = defaultdict(list)
    counts = Counter()
    for name, group, doi, number in data:
        groups[name, group].append(doi)
        abstract = re.sub('<[^>]+>', ' ', records.get(doi, {}).get('abstractText', ''))
        tokens = re.findall(r'\b\d+\b', re.sub(r'(?<=\d),(?=\d{3}\b)', '', abstract))
        if not doi:
            status = 'no DOI'
        elif not abstract:
            status = 'no abstract'
        elif not number:
            status = 'no count'
        else:
            status = 'present' if number in tokens else 'absent'
        counts[status] += 1
        print(name, doi, number, status)
    pairs = [v for v in groups.values() if len(v) > 1]
    print(counts, len(pairs), pairs)
    assert sum(counts.values()) == 77


if __name__ == '__main__':
    if '--papers' in sys.argv:
        data = json.load(sys.stdin)
    else:
        from cebctime import get, topic, clean
        data = extract(get, topic, clean)
    if '--extract' in sys.argv:
        print(json.dumps(data))
    else:
        audit(data, lookup([d for _, _, d, _ in data if d]))
