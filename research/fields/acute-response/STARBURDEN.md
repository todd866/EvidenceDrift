# Did illness burden improve in every STAR*D nonremitter group?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTARBURDEN.md). Please use public evidence only.

**Five of seven nonremitter p-values in Table III cannot follow from the reported paired tests.** Two fail the paper's own .01 threshold. All seven whole-group results and all seven remitter results are consistent with their printed significance claims.

[IsHak et al. (2014)](https://doi.org/10.31887/DCNS.2014.16.2/rcohen) analysed 749 people with complete second-step measurements. Their composite illness burden score combines depression symptoms, functioning and quality of life. The [typeset table, pp. 180–181](https://pmc-oa-opendata.s3.amazonaws.com/PMC4140511.1/PMC4140511.1.pdf#page=10) gives p < .0001 in every treatment row for every group. The accompanying results text also applies that claim to nonremitters.

## Reconstructing the nonremitter column

| Treatment | n | Mean change (SD) | Paired p | Range allowing rounding |
|---|---:|---:|---:|---:|
| Bupropion | 95 | −0.34 (1.02) | .00161 | .00131–.00196 |
| Sertraline | 96 | −0.42 (0.97) | .0000514 | .0000391–.0000672 |
| Venlafaxine | 87 | −0.49 (0.86) | .000000831 | .000000583–.00000118 |
| Cognitive therapy | 20 | −0.39 (0.99) | **.0942** | .0888–.0998 |
| Citalopram + bupropion | 95 | −0.33 (0.91) | .000636 | .000497–.000809 |
| Citalopram + buspirone | 111 | −0.27 (0.93) | .00279 | .00222–.00348 |
| Citalopram + cognitive therapy | 37 | −0.40 (1.01) | **.0212** | .0192–.0234 |

The table supplies the SD of the change, so no baseline-to-exit correlation needs to be guessed. Compute |mean change| × √n / SD of change with n − 1 degrees of freedom. The range varies the displayed mean and SD by up to .005 in opposite directions. Even halving the smallest two-sided p in each range leaves the same five incompatible with .0001. The subgroup means and variances reconcile with the whole groups within rounding.

All seven mean changes indicate improvement. The problem is the reported certainty. A table production error could explain it. The summaries cannot identify its origin. Comparing outcomes within groups defined by remission after treatment cannot establish a treatment effect in people who would fail to remit under any treatment.

## Does changing the outcome change the apparent winner?

The [original randomised switch study](https://pubmed.ncbi.nlm.nih.gov/16554525/) compared three medications in 727 people. The highest observed remission rate moves from venlafaxine on the clinician scale to sertraline on the self-report scale. The authors found no significant treatment differences.

| Switch | Original clinician remission | Original self-rated remission | Later complete records | Remission in Table III | Normal quality of life | Normal functioning |
|---|---:|---:|---:|---:|---:|---:|
| Bupropion | 21.3% | 25.5% | 121 | 21.5% | 20.7% | 25.6% |
| Sertraline | 17.6% | 26.6% | 131 | 26.7% | 17.6% | 31.3% |
| Venlafaxine | 24.8% | 25.0% | 121 | 28.1% | 14.0% | 28.1% |

The last three outcomes come from Tables II and III of the secondary analysis. Each has a different numerical leader within the same 373 records. These are descriptive exit rates, sensitive to selection, baseline differences and sampling noise. A rule that always picks the highest percentage would choose three different drugs. The data do not establish that any such choice benefits the next patient.

## Did the disputed result travel?

Of 23 citing records returned by [Europe PMC](https://europepmc.org/article/MED/25152656#citedby), 21 yielded versioned full-text XML. Twenty had a directly linked citation paragraph. None of those passages repeated the disputed subgroup p-values. Citation ranges, unlinked mentions and other literature may be missed. No change in clinical guidance has been shown.

A separate issue appears in [Sjögren et al., reference 21](https://pmc.ncbi.nlm.nih.gov/articles/PMC13276756/). They describe a normality cutoff of 67 when discussing IsHak et al. The cited 2014 Table II specifies 70.47. On the 14-item scale transformed as (sum − 14) × 100 / 56, raw totals 52 and 53 clear 67 but fail 70.47. This establishes a difference in definitions. Its numerical effect needs the score distribution.

[Calculation and source pins](starburden.py) · [First-step recovery audit](STARCOUNT.md). The optional `--cites` check verifies the 21 source hashes and citation locations. It does not infer endorsement from a citation.
