# Did the same people improve twice?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPAIRED.md). Please use public evidence only.
**Unit correction** — [One review row combines two randomised trials](STRATA.md). All counts and omissions here use the twelve printed rows.


The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/) reports response at two weeks and at acute end. Mirtazapine leads at both visits in the pooled counts. A patient can respond at both, only once or neither. The two totals omit which path occurred. Even a response at both visits allows a relapse in between.

## What the review margins imply

Assume each arm uses the same coded cohort at both visits. With N people and E early and L late responders, exactly B respond twice if the four counts B, E−B, L−B and N−E−L+B are nonnegative. [Lean](Paired.lean) proves necessity and sufficiency. [The calculation](paired.py) uses the [12 trial rows](check.py) separately and weights each trial's difference in proportions by its combined arm size, using the same weights for both treatments. Each extreme has a feasible table in every arm. These are bounds on the recorded sample, conditional on the counts, including imputation. They do not quantify sampling uncertainty or identify an individual treatment effect.

| Restrictions | Mirtazapine, both visits / 1,314 | SSRI, both visits / 1,312 | Standardised difference in percentage points |
|---|---:|---:|---:|
| Margins alone | 25–386 | 6–277 | −19.22 to +28.88 |
| Nonnegative early–late association in every arm | 240–386 | 166–277 | −2.86 to +16.69 |

The second row requires N×B ≥ E×L. Excluding the trial with imputed response leaves −2.88 to +16.77 points under that assumption. An exact integer sensitivity check imposes a further floor on B/E in every arm. A floor of 9/13 still permits a slight reversal. Any strictly higher floor forces a positive standardised difference, with or without the imputed trial. The minimum jumps from −0.046 to +0.030 points with all trials. This is a sufficient uniform assumption for direction, with no claim that it holds or that the margin matters clinically.

## What other sources actually tracked

[Australian mirtazapine product information, pp. 10–12](https://www.avallon-pharma.com.au/_webedit/uploaded-files/All%20Files/Feb%2022/pi-noumed-mirtazapine-06sep2021%281%29.pdf#page=11) reports a secondary hazard ratio of 1.58 (95% CI 1.37–1.82) for onset within three weeks of a sustained 50% total-score reduction, assessed over six to eight weeks. This evidence favours earlier sustained response on that definition. The corresponding Bech factor estimate is 1.22 (1.05–1.42). No formal difference between those estimates is inferred. The text below Table 3 lists depressed mood among omitted secondary measures and reports no significant advantage on that item. The document cautions about individual clinical benefit.

Both sources say twelve trials. The product document reports 2,807 participants and four fluoxetine and two fluvoxamine comparisons. The review reports 2,626 and five and one respectively. Neither treating them as identical nor adding them as independent evidence is justified. The hazard ratio cannot supply the missing paired count in the review. A [separate prognostic analysis](https://pubmed.ncbi.nlm.nih.gov/12716243/) uses a lower early threshold and later response at weeks four and six, again a different question.

An evidence system should retain the cohort, threshold, visit window, intervening observations and whether the same people were followed across events. A summary saying just “faster recovery” loses all five. Independent verification pending.
