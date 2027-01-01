# Can the same depression results favour either treatment in older people?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLUNG_SEVEN.md). Please use public evidence only.

Yes, for the summaries reported by one trial cited in [Recommendation 15](https://pmc.ncbi.nlm.nih.gov/articles/PMC13613263/). The guideline discusses perioperative care for older people with lung cancer. In [reference 184](https://pmc.ncbi.nlm.nih.gov/articles/PMC9068169/), the mean depression score fell by 6.75 points with adjunctive CBT and 1.69 with usual care. How much did the older participants improve?

## What gets lost between the trial and the guideline

We built two synthetic examples using only Tables 1 and 3. Both reproduce the printed age, baseline, follow-up and change means and sample SDs in both arms to the reported precision. The examples keep every synthetic pair of depression scores intact. Only the assignment of ages to the control pairs changes.

| Mean improvement in Hamilton depression points | CBT | Control | CBT minus control |
|---|---:|---:|---:|
| All 16 per arm, either example | 6.75 | 1.6875 | +5.0625 |
| Age 65 or older, example A | 4.25 | −0.25 | +4.50 |
| Age 65 or older, example B | 4.25 | 5.25 | −1.00 |

Both examples assign four people per arm to the older group, each arm starting at a mean of 13.5 in that group. We chose 65 as an illustrative threshold. Neither the subgroup sizes nor their outcomes are observations. The result concerns an observed difference in changes, not a causal interaction. Randomisation helps estimate an average treatment effect but cannot restore the missing link between age and outcome in a published table.

[LungSeven.lean](LungSeven.lean) checks integer witnesses found by constraint solving, inclusive half-unit rounding, distinct indices and opposite directions. [Python](lung_seven.py) independently compares them to the original XML, assigns the ages and recomputes the contrasts. We matched the stated moments only. We did not fit other endpoints, rank tests or individual records. The examples demonstrate possibility, with no estimate of probability.

## All seven citations in the CBT rationale

The guideline grades anxiety 1B and a possible depression benefit 2C. We looked for CBT or CBT-based care in older patients undergoing lung cancer surgery.

| Reference | What we could verify |
|---|---|
| [179](ONCOLOGY.md) | A mixed-cancer trial restricted to ages 18–50. No lung cancer listed. |
| [180](https://www.xinyixue.cn/cn/article/pdf/preview/10.3969/j.issn.0253-9802.2024.12.010.pdf#page=10) | Direct match by title for anxiety and chronic pain. A bilingual citation gives [the original DOI](https://doi.org/10.3969/j.issn.1672-187X.2023.06.016) and a different journal rendering from the guideline. |
| [181](https://ddyylc.cbpt.cnki.net/portal/journal/portal/client/paper/6283f3d4fdcb93dfbc5fa61b5843f7e9) | CBT-based nursing after thoracoscopic surgery matches by title. Delirium and negative emotions are named. Specific measures remain unverified. |
| 182 | The guideline names preoperative health education. CBT content unknown. We could not independently locate this paper. |
| [183](https://pubmed.ncbi.nlm.nih.gov/36647953/) | A 12-month reminiscence programme in 138 older postoperative patients. Depression scores differed at months 9 and 12 while depression rates did not differ at any time. |
| [184](https://pmc.ncbi.nlm.nih.gov/articles/PMC9068169/) | Hospitalised patients under investigation for lung cancer. Eligibility did not require surgery or older age. |
| [185](https://pubmed.ncbi.nlm.nih.gov/38280276/) | Advanced cancer meta-analysis. Its [publisher abstract](https://www.sciencedirect.com/science/article/pii/S0163834324000240) reports 1,597 patients overall but 1,861 for depression across 15 studies. Both cannot count unique patients from the same cohort. The excess of 264 could reflect counting conventions or a reporting error. |

The links for 180 and 181 corroborate bibliographic details through other publications. We have not verified their full reports. Two titles directly match the population, setting and intervention. That count says nothing about their effect sizes. Indirect evidence can be useful if its transfer assumptions hold.

## Overlap and consequences

On 1 January 2027 the [Europe PMC reference list for 185](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/38280276/references?format=json&pageSize=500) contained 55 entries, 54 titled. Screening titles and indexed identifiers found a chemotherapy report and no confirmed match to 179–184. The search for 185 ended in May 2023, before the listed publication year of 182. The two 2023 surgical papers share an author name and setting description. We lack recruitment sites, dates and registration identifiers to establish whether participants overlap. The excess count in 185 does not establish duplication.

Two AI readers checked the citation descriptions and available trial extracts. The second reader agreed on the two title matches but missed the denominator discrepancy. No human review recorded. We cannot infer what the panel would recommend after removing indirect sources or whether care changed.
