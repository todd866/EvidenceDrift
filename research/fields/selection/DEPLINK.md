# Which sponsor looks more transparent depends on where you search

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FDEPLINK.md). Please use public evidence only.

The [integrated depression collection](https://pmc.ncbi.nlm.nih.gov/articles/PMC13049435/) has 8,853 records, 3,094 with associated PubMed IDs. The authors used AACT result and derived links and excluded background entries. EU records lacked the same linkage. Dividing the two totals would mix ongoing studies and incompatible sources.

Using [version 2](https://doi.org/10.18742/30217441.v2), I retained 2,557 completed ClinicalTrials.gov records with recorded completion years 2010–2020. The [registry API](https://clinicaltrials.gov/data-api/api) returned all IDs. Of these, 1,991 currently met the completed, randomised, interventional filters. These are depression-related records, including prevention and comorbidity, with one count per NCT ID. A link means at least one PMID in the workbook. A posting means a first results posting through 2023. The channels have different observation windows.

| Group | Both | Link only | Post only | Neither |
|---|---:|---:|---:|---:|
| All | 396 | 773 | 205 | 617 |
| Academic/public, drug | 116 | 81 | 68 | 60 |
| Healthcare industry, drug | 104 | 21 | 65 | 68 |
| Academic/public, no drug | 152 | 620 | 61 | 436 |
| Healthcare industry, no drug | 6 | 13 | 8 | 12 |

Small and unclassified sponsor groups appear only in the total here. Among 822 without a link, 205 (24.9%) had posted results. Another 12 of the 617 had a later posting. A link can concern a secondary analysis. Neither channel establishes whether prespecified outcomes, deterioration or patient priorities were fully reported. Absence from both cannot establish suppression or even nonpublication.

## Drug trials on shared support

Require positive actual enrolment. Match by exact completion year and size (<50, 50–99, 100–249, 250–499, 500+), then additionally by registry phase combination. Drop cells missing either sponsor group. Weight each remaining cell by industry count. These are descriptive standardised rates. Sparse cells can give individual academic studies considerable weight.

| Matching | Sponsor | Records | PMID link | Registry post | Either |
|---|---|---:|---:|---:|---:|
| Year, size | Academic/public | 305 | 69.03% | 55.91% | 86.72% |
| Year, size | Industry | 193 | 43.52% | 61.14% | 71.50% |
| Plus phase | Academic/public | 90 | 70.58% | 49.36% | 82.06% |
| Plus phase | Industry | 114 | 44.74% | 63.16% | 75.44% |

Only 114/258 industry drug records survive the stricter specification. Sponsor labels come from the workbook and include device firms and contract research organisations in healthcare industry. They do not identify every funder. Disclosure duties, countries, registration practices, intervention and selection into shared cells may explain differences. These exploratory comparisons cannot establish a sponsor effect or the direction of unseen findings.

[deplink.py](deplink.py) checks [the workbook](https://ndownloader.figshare.com/files/63957237) and caches registry fields by query. Sorted API snapshot SHA256 was 61aea39003a736d38edcd70bbdb5fc7b43d88a8b226ee0ada37758ae61fd8ea7. Live records may change. A useful next audit would manually verify primary results among linked papers and search for unlinked papers in a blinded sample from each sponsor group.

[What do the publication links contain?](LINKROLES.md) checks the indexed articles and follows one protocol to the response data.
