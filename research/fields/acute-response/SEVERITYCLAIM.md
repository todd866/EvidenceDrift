# Did the review find greater antidepressant benefit in more severe postpartum depression?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSEVERITYCLAIM.md). Please use public evidence only.

**The review could not run that comparison.** A [2025 peripartum depression guideline](https://doi.org/10.1192/bjp.2025.43) cites Brown et al. as showing superiority over placebo “especially in women with moderate-to-severe depression” in its pharmacological treatment discussion, reference 43. The cited review identifies severe illness as an evidence gap.

## Follow the claim

| Source | What the reader can establish |
|---|---|
| [Brown et al., methods, PDF page 23](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=23) | The reviewers planned to compare mild-to-moderate with severe depression. The guideline groups moderate illness with severe illness instead. |
| [Results, PDF page 35](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=35) | Too few studies were available for any planned subgroup analysis. |
| [Discussion and conclusions, PDF page 38](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=38) | The discussion draws on general depression studies for the severity argument. The review says evidence for more severe postpartum illness is insufficient. |
| [Guideline, Table 4, R20](https://pmc.ncbi.nlm.nih.gov/articles/PMC12550661/#tbl4) | Strong recommendation, low-quality evidence. The panel asks clinicians to consider individual risks, prior response, history, preferences and infant health. The recommendation contains no quantitative severity threshold. |
| [CANMAT guideline, reference 352](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985483/) | The authors distinguish expected similarity to efficacy outside the perinatal period from the postpartum trial evidence. They cite the same review for the latter. |

“Especially” might express a clinical priority rather than a larger relative effect. That priority could follow from the consequences of untreated illness. Neither a larger treatment effect nor stronger postpartum trial evidence in that subgroup follows from Brown's analysis. The guideline acknowledges limited evidence nearby.

## Why the distinction survives a perfect meta-analysis

Suppose half a trial population has severe illness. On a common raw score scale, average improvements over placebo of 1 and 5 points in the two severity groups produce the same pooled improvement as 5 and 1. The implied priorities reverse. Even exact knowledge of the pooled mean cannot distinguish these examples. These are illustrative values, not estimated trial effects. The [separate sensitivity audit](SCALESWITCH.md) concerns precision and scale selection. Resolving it would still leave the subgroup question open.

An evidence system should record the overall effect, prespecified subgroup, whether it was estimated, population used for extrapolation and recommendation grade separately. A teaching card attributing a severity interaction to this review would be wrong. We found no evidence that removing this attribution would reverse R20 or change an actual prescribing decision.

## Search and checks

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/33580709/citations?pageSize=1000&format=json) returned 74 records on 1 January 2027. Of 63 with PMC identifiers, 59 yielded full XML. [The checker](severityclaim.py) identifies the review in all 59 bibliographies. It finds 78 explicit body pointers in 55 articles. A pointer may be part of a citation range. Nine windows of 240 characters on either side contained the word severe or a moderate-to-severe expression. These include unrelated neighbouring statements. We also inspected guideline titles independently of that filter.

Three contrasting examples preserve uncertainty in more severe cases ([PMC12179039](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179039/), [PMC13197248](https://pmc.ncbi.nlm.nih.gov/articles/PMC13197248/), [PMC13630195](https://pmc.ncbi.nlm.nih.gov/articles/PMC13630195/)). The filter misses synonyms and unlinked citations. These counts give search coverage only. The interpretation of the guideline is manual.

XML SHA-256 for the two guidelines in table order is `d511728cf1552eb99bf5ffbb2cc12b8730bf27380c7b7ce627c4fc3923ddf073` and `ae3ab8ae15cdd0d726404b6c1d54b6bdacc908fe44ca80a40581b6c18606473a`. [Review PDF pin](RISKMATCH.md).
