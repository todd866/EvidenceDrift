# Who counted as treated in MIND-IT?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIND_CARE.md). Please use public evidence only.

The [MIND-IT follow-up](https://pubmed.ncbi.nlm.nih.gov/23272985/) asks whether offering a depression programme after myocardial infarction improved survival. Its abstract also reports a mortality advantage for patients classified as receiving depression treatment. That second group includes 21 people who received placebo only. The authors explicitly discuss the ambiguity, analyse both classifications and warn about confounding.

## Three comparisons in the same report

[Zuidersma et al., Figure 1, pages 27–28 and Table 2](https://pure.rug.nl/ws/files/6789528/Zuidersma_2013_J_Psychosom_Res.pdf) provide the counts and survival analyses. One of 331 randomized participants died before the intervention and was excluded. Of the remaining 330, treatment status was available for 311.

| First group versus comparator | Deaths | Published mortality HR (95% CI) | P |
|---|---|---|---:|
| Programme assignment versus usual care, analysed sample | 26/208 vs 20/122 | 0.74 (0.41–1.33) | .310 |
| Received care including placebo only versus none | 16/168 vs 26/143 | 0.52 (0.28–0.97) | .041 |
| Received active care versus none or placebo only | 14/147 vs 28/164 | 0.56 (0.29–1.05) | .072 |

The two receipt estimates are similar. A rule that retains only P below .05 would treat them differently. Neither comparison preserves random assignment. The [later scoping review](https://doi.org/10.1161/JAHA.120.018686) reports the 0.52 result separately from allocation. Its MIND-IT summary does not show the alternative 0.56 estimate. The [2025 review](MI_UNITS.md) uses 168 and 143 under antidepressant and placebo columns in its supplement, even though those numbers refer to broader categories.

## Can we recover even the direction of the medication association?

Among the 311 with known status, the report identifies 95 with recorded active medication. These comprise 70 in the nested trial who took active medication at some point, 17 receiving open pharmacotherapy and 8 receiving pharmacotherapy in usual care. Another 52 received nonpharmacological care, 21 received placebo only and 143 received no depression treatment.

Three of 27 medication responders and five of 43 nonresponders died. That fixes eight deaths among the nested 70. Six more deaths among 147 active-care recipients must fall somewhere among the other 25 medication recipients and 52 nonpharmacological care recipients. The published mortality counts used here do not allocate those six.

| Possible allocation | Recorded medication | Other known status | Crude difference |
|---|---:|---:|---:|
| All six among nonpharmacological care | 8/95 | 34/216 | −7.32 percentage points |
| All six among other medication recipients | 14/95 | 28/216 | +1.77 percentage points |

[Lean](MindCare.lean) proves every integer from 8 through 14 is feasible and no other count is, conditional on these margins. The construction also respects both assignment-arm death totals, the two placebo-only deaths, 26 deaths with no care and four with unknown status. The 19 unknown statuses split 15 and four by subtraction from analysed arm sizes. [Python](mind_care.py) independently enumerates 420 aggregate tables. Those tables are not equally likely patient histories.

This is a bound on crude proportions during observed follow-up. It does not reconstruct event times, adjusted models or the causal effect of medication. The limits concern what can be inferred from these reported counts. They are not estimates of drug harm or benefit. Even a single additional count, deaths among the 25 other medication recipients, would settle the crude direction. Estimating a causal effect would still require accounting for treatment selection, timing and crossover.
