# A survival claim in a proposed imaging protocol

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fabcde.md). Please use public evidence only.

The introduction to a [rural US paediatric trauma imaging proposal](https://pmc.ncbi.nlm.nih.gov/articles/PMC11749939/) links better survival and reduced radiation at paediatric centres to references 11 and 12. The two references support a narrower claim.

| Source | What it can establish for this question |
|---|---|
| [11, Brazilian observational series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7375395/) | One centre, 64 children, zero deaths. There is no between-centre contrast. |
| [12, registry comparison](https://pubmed.ncbi.nlm.nih.gov/26778841/) | Adult vs paediatric centres had whole-body CT rates of 31.4% vs 17.6%. Reported mortality was 2.2% vs 2.1%, p = 0.37. The abstract reports no mortality difference. |

Scan use is a proxy for radiation exposure. A non-significant mortality comparison leaves open both benefit and harm. Neither citation establishes the survival advantage. The proposal's own 155-patient review describes local practice. The paper calls its Figure 2 protocol unvalidated. We have no evidence the citation changed a rule, implementation or care.

A [separate 56-study synthesis](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2809636) found lower mortality odds at paediatric centres and rated the evidence very low certainty. Its comparison concerns definitive care of hospitalised children. The decision to transfer a specific child and the effect of a particular imaging algorithm require additional evidence.

[Lean](Support.lean) separates the endpoints. A reader codes the comparisons and directions from the papers. The proof checks that adding more references without the missing comparison cannot satisfy a conjunction, even allowing scan use as the proxy. This is a necessary support check. It cannot assess the quality of the reader's coding or causal validity.

## Why the source version matters

The [Brazilian study](https://tsaco.bmj.com/content/5/1/e000451) gives four different percentages depending on whether one reads its abstract or Table 4. The table totals also equal the sums of three specialty columns and match the results narrative.

| Domain | Abstract | Table 4 | Count out of 64 |
|---|---:|---:|---:|
| Airway | 17.2% | 12.5% | 8 |
| Breathing | 59.4% | 17.2% | 11 |
| Circulation | 95.3% | 59.4% | 38 |
| Disability | 28.8% | 95.3% | 61 |
| Exposure | 18.8% | 18.8% | 12 |

An automated rule selecting the two lowest percentages would choose airway and exposure from the abstract, airway and breathing from the table. This illustrates a potential allocation change. The rule ignores indication, urgency and costs. No such allocation was observed. Resolving the actual measurements requires the underlying records.

## Two tables disagree about the same studies

In the [2024 ABCDE scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11437753/), seven of 57 linked Table 1 rows differ in year from their bibliography entry. Online and print dates can differ. Screening for reciprocal year differences under the same first surname returns one pair.

* Table 1 links the 2020 observational sample of 64 to reference 24, which actually describes the [2021 checklist intervention in 80 patients](https://pubmed.ncbi.nlm.nih.gov/34128087/).
* The 2021 intervention row links to 25, the 2020 series of 64. Table 2 and the prose on checklist use follow the bibliography. A global replacement would damage correct links.

The review summarises clinical adherence as 18%–84% with references 5 and 25. The [Dutch study, Table 5](https://www.njmonline.nl/getpdf.php?id=1828) gives a mean completeness score of 83.5 in 50 assessments, from a cohort of 270. Reference 25 gives 34.1% overall and separately reports a range starting at 17.9%. The precise extraction rule is unresolved. The endpoints cannot be read as two directly comparable whole-cohort means. The review itself warns about comparability.

## Search coverage

[Replay](abcde.py) uses two separate Europe PMC citation frames. The [Canadian checklist study](shared-code.md) had 30 citing records, including two preprints excluded from the MED lookup. Fifteen of 28 MED records yielded explicit full-text body links. The ABCDE review cites the team-leader association. We did not establish propagation of the stronger all-tasks interpretation.

For the Brazilian study, 10 of 17 citing records yielded explicit body links. None of these ten matched the five exact abstract decimals in directly linked paragraphs or table rows. This misses paraphrases, rounding, collapsed citation ranges, other locations and unavailable papers. A [Ghanaian study](https://doi.org/10.1007/s00268-022-06507-y) describes a rounded 13%–59% range excluding disability, consistent with the table. These searches were purposive and overlap at the ABCDE review. They cannot estimate prevalence.
