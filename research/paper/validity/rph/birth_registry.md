# Which infertility trials posted a live-birth result?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fbirth_registry.md). Please use public evidence only.

The [assisted hatching result](hatch.md) did not generalise descriptively to our mixed registry sample. Among the 28 trials with recoverable two-group comparisons, the median absolute clinical pregnancy difference was **5.02 percentage points without a live-birth result and 6.32 with one**. The studies asked different questions. This is a check against assuming that every trial lacking a later endpoint will show a larger early effect.

## A different pattern by sponsor

The [query](birth_registry_fetch.py) returned 166 randomised records with posted results under the condition Infertility. Of these, 40 had a numerical result labelled clinical pregnancy alone, 13 both clinical pregnancy and live birth, 16 live birth alone and 97 neither. Here “alone” concerns just the two labels. Among the 53 with clinical pregnancy data, 13 marked that outcome primary and three marked live birth primary.

| Lead sponsor | Live birth alongside clinical pregnancy | Restricted to clinical pregnancy primary |
|---|---:|---:|
| Industry | 4/33 (12%) | 1/4 |
| Other classes combined | 9/20 (45%) | 3/9 |

Exploratory two-sided Fisher p = .0102 overall and 1.0 in the small restricted set. Registry lead sponsor is not a complete account of funding. This contrast is sensitive to which trials enter. For instance, [NCT02047227](https://clinicaltrials.gov/study/NCT02047227?tab=results) includes an oocyte count as primary and both later endpoints. [NCT03738618](https://clinicaltrials.gov/study/NCT03738618?tab=results) emphasises cumulative ongoing pregnancy. Endpoint selection may be part of the mechanism itself. Restricting by primary outcome cannot isolate the causal effect of sponsorship.

## Recovered comparisons

| Numerical title match | Trials | Median participants analysed | Median absolute pregnancy difference (points) | Fisher p below .05 |
|---|---:|---:|---:|---:|
| Clinical pregnancy only | 20 | 186.5 | 5.02 | 3 |
| Both | 8 | 278.5 | 6.32 | 2 |
| Clinical pregnancy only, denominators sum to enrolment | 7 | 170 | 4.61 | 0 |
| Both, denominators sum to enrolment | 5 | 939 | 5.28 | 2 |

In the eight paired trials, the absolute difference shrank in five, grew in two and stayed unchanged in one. Both nominally significant pregnancy contrasts also passed .05 for live birth under crude Fisher tests. The five enrolment-matched pairs had four decreases and one increase. For example, [NCT04969822](https://clinicaltrials.gov/study/NCT04969822?tab=results) moved from 1.69 to 3.75 points. Crude tests ignore prespecified margins, adjustment and multiplicity. These counts do not grade trial success. Sample size changes the expected absolute difference even under a null effect. The two groups include different interventions, active comparators and placebos. This registry frame is separate from the original review, with no assurance of zero trial overlap.

## What the screen establishes

[Plan](birth_registry_plan.md) · [screen](birth_registry.py) · 166 study decisions and extracted counts · [registry structure](https://clinicaltrials.gov/data-api/about-api/study-data-structure). The raw JSON snapshot is pinned by digest. The CSV preserves study IDs and derived counts as registry records can change. C and L indicate a matching outcome title with a numeric measurement. The primary field uses the same codes. The two live-birth columns use the corresponding clinical pregnancy denominators. These are registry group positions, with no assumption about treatment direction.

We excluded titles describing miscarriage or preterm delivery among pregnancies or births and did not infer live birth from a delivery label. A title can still misclassify the construct. [NCT00951171](https://clinicaltrials.gov/study/NCT00951171?tab=results) describes a positive beta-hCG test. It stays in the title count only. Registry absence cannot establish noncollection or absence from publications. The query represents neither all fertility research nor all registered trials.

Of 53 records, nine failed the two-group screen, 14 were set aside by manual endpoint or population checks and two had unresolved percentages. The first numerical match and first eligible positive category were used, with unique integer recovery required at printed decimal precision. For multiple schedules the first table may address a different window. In [NCT05103228](https://clinicaltrials.gov/study/NCT05103228?tab=results) the first birth row gives 15/94 versus 10/91. Substituting cumulative births (17/94 versus 13/91) also gives a smaller contrast than cumulative clinical pregnancy. Equal denominators cannot prove identical patient sets.

The manual exclusions followed inspection of the tables. In particular, [NCT01103973](https://clinicaltrials.gov/study/NCT01103973?tab=results) shows 20% and 52%. Its [publication](https://pubmed.ncbi.nlm.nih.gov/21496800/) identifies these as second-cycle rates. Excluding that selected group reduced the clinical-only median from 5.42 to 5.02 points. Other reported participant sets include modified intention-to-treat populations. The enrolment sensitivity above limits reliance on these choices. Publications were not exhaustively reconciled.

[Current protocol titles](intent.md) extend the sponsor comparison to completed trials without posted results.

[Who reaches embryo transfer?](selection.md) bounds the effect among patients who would reach transfer under either strategy.

[Who gets into the comparison?](full_frame.md) widens the denominator to include completed trials without registry results.
