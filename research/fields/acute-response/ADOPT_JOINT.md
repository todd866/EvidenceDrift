# When two scales agree on the gain, do they agree on the patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FADOPT_JOINT.md). Please use public evidence only.

[Blake et al., ADOPT PGx, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13150636/). Of 1,460 randomised participants, 692 had a genetic result considered actionable for SSRI prescribing. Its actionable subset included 351 guided and 341 usual-care participants.

At three months prescribing concordance increased by 10.2 percentage points. The primary change in PROMIS depression T score differed by −0.3 (95% CI −1.5 to 1.0). At six months both secondary remission comparisons favoured guidance. Their confidence intervals were unadjusted for multiplicity. There is also supporting continuous evidence at six months (adjusted time-trend difference −1.9, CI −3.1 to −0.8). A null three-month result cannot settle a six-month question.

Six-month definition | Guided | Usual care | Reported gain
---|---:|---:|---:
PROMIS raw ≤16 | 153/317 | 122/310 | 8.9 pp
PHQ-8 ≤4 | 95/318 | 65/309 | 8.8 pp

The two comparisons reuse participants. At least 25 people in each arm crossed only the PROMIS threshold among those with both measures. For instance, at most 33 guided participants lacked PHQ-8, leaving at least 120 PROMIS remitters with both measures, of whom at most 95 met both thresholds. A difference between thresholds is not evidence that either answer is false.

## How many classifications must differ?

**At least 23.8% of PROMIS remitters who completed both forms missed the PHQ-8 threshold.** This pools the two arms to describe classification. It cannot measure the effect of treatment. The numerator is at least 50 people, 25 per arm. Missing forms do not count as missed thresholds.

Of 275 PROMIS remitters, at most 65 could lack PHQ-8, leaving at least 210 with both assessments. Only 160 people in total met the PHQ-8 criterion. Even if all 160 also met the PROMIS criterion, 50/210 would disagree in this direction. More paired PROMIS remitters can only raise that minimum fraction.

Let m count those missing both forms. Only 65−m people can be missing PHQ-8 alone. The sharp minimum is therefore (50+m)/(210+m). The code constructs feasible tables for every split of m across arms allowed by the margins.

Missing both | Smallest possible number meeting only PROMIS among paired respondents | Minimum fraction of paired PROMIS remitters
---|---:|---:
0 | 50 | 23.81%
32 | 82 | 33.88%
64 | 114 | 41.61%

The values of m are scenarios. The 50 people at minimum do not represent 50 incorrect diagnoses. A follow-up rule triggered by failing a cutoff would flag different people depending on the instrument even if the estimated treatment gains agreed. Neither scale establishes whether someone has recovered their previous daily functioning. The trial did not test such a follow-up rule.

## Stress test of a different outcome

Ask how many of those assessed on both met both definitions. This is an illustrative stricter classification, neither a registered outcome nor a gold standard. Different completion patterns could select different patients across arms. This is a descriptive comparison, not an ITT effect.

* The number assessed on both is between 284 and 317 guided, 278 and 309 controls. The margins alone permit a joint remission difference from −23.38 to +33.45 percentage points. These wide logical limits ignore likely positive association.
* To erase the advantage requires **at least 54/284 (19.01%)** guided disagreement. That extreme requires unusually selective missingness. One feasible witness has guided paired counts (both, PROMIS only, PHQ only, neither) of (66,54,0,164) and controls (65,25,0,188). All 33 guided participants observed only on PROMIS remit by it.
* If as many participants as possible completed both instruments, erasure requires **at least 115/317 (36.28%)** guided disagreement. A witness is (66,87,28,136) versus (65,56,0,188), assigning the one guided PHQ-only respondent remission and the one control PROMIS-only respondent remission. The actual overlap matters.

## Separate checks on interpretation

The [supplement, eTables 7–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC13150636.1/jamanetwopen-e2610609-s002.pdf) reports treatment-by-actionability interaction p-values of .1277 and .1144 for six-month continuous PROMIS change. A significant contrast within the actionable subgroup does not establish that the treatment effect differs between genetic subgroups. These are exploratory comparisons.

A smaller reporting discrepancy concerns baseline dispersion. The usual-care PROMIS T score has SD 7.0 in the time-trend paragraph and 7.9 in Table 1 and eTable 7. Using 351 and 341 baseline observations, ordinary sample SDs and allowing rounding, the prose values give an overall SD at most 7.898. Table 1 reports 8.2, compatible with its own group entries. A transcription error is plausible. This check leaves the six-month counts unchanged.

## Verification

[Enumeration](adopt_joint.py) reads [pinned XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13150636.1/PMC13150636.1.xml) and constructs nine-cell tables with minimum discordance for every allowed paired denominator and double-positive count. [Lean](AdoptJoint.lean) proves the lower bounds conditional on these margins. A three-by-three table per arm (meets, misses, missing for each instrument) would settle the paired question without releasing individual records. It would still leave the mechanism and durability open. The observed benefit on each individual instrument survives this exercise.

Use Lean 4.36.0 and pass the linked XML file path to the Python script. The checks use aggregate counts only.
