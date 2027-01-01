"""Check live CEBC pages and Europe PMC. --papers runs only the abstract checks."""
from collections import Counter
from html import unescape
import json
import re
import sys
from urllib.request import urlopen

topic = 'https://www.cebc4cw.org/topic-area/mental-health-prevention-and-or-early-intervention-child-adolescent-programs/'
jama = '10.1001/jamanetworkopen.2022.42544'
jaac = '10.1016/j.jaac.2021.10.023'


def get(url):
    with urlopen(url, timeout=45) as response:
        return response.read().decode()


def clean(s):
    return ' '.join(unescape(re.sub('<[^>]+>', ' ', s)).split())


def screen(fetch):
    cards = fetch(topic).split('<h2 class="program-card__title"')[1:]
    ratings = {}
    for card in cards:
        url = re.search(r'href="([^"]+)"', card)[1]
        grade = re.search(r'scientific-rating__rating--rating-[^"]+">([^<]+)', card)[1]
        assert ratings.setdefault(url, grade) == grade
    print(Counter(ratings.values()))
    assert Counter(ratings.values()) == {'1': 9, '2': 3, '3': 12, 'NR': 1}
    counts = Counter()
    switched = 0
    for url, grade in ratings.items():
        if grade != '1':
            continue
        articles = re.findall('<article class="mb-5">(.*?)</article>', fetch(url), re.S)
        rows = set(clean(a) for a in articles if 'Type of Study:' in a)
        assert rows
        tally = Counter()
        for row in rows:
            duration = row.split('Length of controlled postintervention follow-up:')[1].strip()
            if duration == 'None.':
                category = 'none'
            elif duration in {'10 months.', '6 months.', '4 months.'}:
                category = 'short'
            else:
                assert re.search(r'years?\b|\b12\b.*months', duration), duration
                category = 'candidate'
            tally[category] += 1
            if jama in row:
                assert all(x in row for x in ('Participants: 2190', 'Twenty-six schools',
                    'Climate Schools', 'hazardous alcohol use', 'weekly alcohol use'))
                switched += 1
        print(url.split('/')[-2], len(rows), dict(tally))
        counts.update(tally)
    print(counts)
    assert switched == 1 and counts == {'none': 37, 'short': 4, 'candidate': 36}


def papers():
    for pmid, doi, terms in [
        (34823025, jaac, ('2190', '26 Australian', 'Climate', 'weekly alcohol', '0.17')),
        (36394873, jama, ('438 participants', '14 schools', 'hazardous alcohol use', '0.87', '1.27'))]:
        url = ('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'
               f'query=EXT_ID:{pmid}%20AND%20SRC:MED&format=json&resultType=core')
        record, = json.loads(get(url))['resultList']['result']
        text = clean(record['abstractText'])
        assert record['doi'] == doi
        for term in terms:
            assert term in text, (pmid, term)
        print(pmid, doi, terms)


if __name__ == '__main__':
    if '--papers' not in sys.argv:
        screen(get)
    papers()
