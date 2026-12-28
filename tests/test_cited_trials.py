import json
import unittest
from xml.etree.ElementTree import fromstring

from evaluation.cited_trials import LINK, cohort, record, report, unpack


def links(sources):
    return json.dumps(
        {
            "linksets": [
                {
                    "dbfrom": "pubmed",
                    "ids": [str(x)],
                    "linksetdbs": [{"dbto": "pubmed", "linkname": LINK, "links": c}]
                    if c
                    else [],
                }
                for x, c in sources
            ]
        }
    )


def work(title, kind):
    return record(
        fromstring(f"""<PubmedArticle>
    <MedlineCitation><Article><ArticleTitle>{title}</ArticleTitle>
    <PublicationTypeList><PublicationType>{kind}</PublicationType></PublicationTypeList>
    </Article></MedlineCitation>
    <PubmedData><ReferenceList><Reference><ArticleIdList>
    <ArticleId IdType="pubmed">2</ArticleId></ArticleIdList></Reference>
    </ReferenceList></PubmedData></PubmedArticle>""")
    )


class Citing(unittest.TestCase):
    def test_preserve_origins(self):
        source = {
            "kind": "Retraction",
            "health": True,
            "med_pair": True,
            "target_pmids": ["2"],
            "notice_pmids": ["1"],
        }
        self.assertEqual(cohort([source, {**source, "med_pair": False}]), {2: 1})
        for extra in [
            source,
            {**source, "target_pmids": ["3", "4"]},
            {**source, "health": False},
        ]:
            with self.assertRaises(ValueError):
                cohort([source, extra])
        self.assertEqual(unpack(links([(2, [4]), (3, [])]), {2, 3}), {2: [4], 3: []})
        for data in [
            links([(2, [])]),
            links([(2, [1, 1]), (3, [])]),
            links([(2, []), (2, [])]),
            links([(2, [4]), (3, [])]).replace(LINK, "pubmed_pubmed_refs"),
            links([(2, [4]), (3, [])]).replace('["2"]', '["2", "3"]'),
        ]:
            with self.assertRaises(ValueError):
                unpack(data, {2, 3})

    def test_notices_and_unavailable(self):
        s = {2: 1, 3: 1, 8: 10}
        records = {
            4: work("A review", "Meta-Analysis"),
            5: work("A systematic review", "Journal Article"),
            6: work("Systematic review", "Retraction Notice"),
            9: work("A study", "Journal Article"),
        }
        r = report(s, {2: [1, 4, 5, 6, 7, 9], 3: [4], 8: []}, records)
        self.assertEqual(
            r["counts"],
            {
                "originals": 3,
                "zero_links": 1,
                "links": 7,
                "own_notice": 1,
                "citing": 5,
                "unavailable": 1,
                "other_notices": 1,
                "typed": 1,
                "title_only": 1,
                "reviews": 2,
                "review_links": 3,
                "review_sources": 2,
                "with_multiple": 1,
            },
        )
        self.assertEqual(r["reviews"][4]["seeds"], [2, 3])
        self.assertEqual(r["reviews"][4]["confirmed_reference_ids"], [2])
        with self.assertRaises(ValueError):
            report(s, {2: [1, 4], 3: [4]}, records)
