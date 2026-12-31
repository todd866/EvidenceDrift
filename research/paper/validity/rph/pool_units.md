# Twenty-six extra events in a live-birth table

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fpool_units.md). Please use public evidence only.

The [2026 review, Table 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC13544563/) lists 230/294 versus 65/103 as live births per transfer. Sum the four tested and four comparison columns in [the donor study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5330984/).

| Source measure | Tested | Comparison |
|---|---:|---:|
| Transfers | 294 | 103 |
| Ongoing pregnancies | 66 + 93 + 37 + 34 = 230 | 13 + 22 + 10 + 20 = 65 |
| Live births | 58 + 87 + 34 + 31 = 210 | 12 + 20 + 9 + 18 = 59 |

Both published numerators match ongoing pregnancy exactly. The difference of 26 counts is an endpoint discrepancy. The table alone cannot explain individual pregnancy outcomes. The source reports live births per thaw cycle, with 104 control thaws and one failed transfer. We use 103 actual transfers for the transfer comparison and separately test 104.

## What changes in the synthesis?

Using the [same random-effects calculation](horizon_pool.md) on the seven transfer rows gives the following risk ratios for testing relative to comparison.

| Analysis | RR | Normal 95% interval |
|---|---:|---:|
| Printed | 1.214 | 1.053–1.401 |
| Replace ongoing pregnancies with births | 1.216 | 1.051–1.408 |
| Use births per thaw instead | 1.219 | 1.052–1.412 |
| Use births per transfer and omit embryo row | 1.197 | 1.008–1.423 |
| Omit both rows | 1.197 | 0.948–1.511 |

Correcting the endpoint alone slightly increases the ratio. Both arms lose similar proportions of events. The normal interval still excludes one after any single additional deletion from the seven rows with corrected births. After omission of the embryo row it excludes one for three of six further deletions. Replacing the normal critical value with a t critical value on five degrees of freedom while keeping the variance fixed gives 0.955–1.501 for the six rows. This is a sensitivity check, not a fitted Hartung–Knapp model.

## An embryo is not a transfer

Another row uses 49/70 versus 53/101. [Its source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9470687/) explicitly counts embryos from autologous oocytes under age 35. Table 1 lists 61 and 68 transfers for these groups. A double transfer with two successful embryos counts twice per embryo and once per successful transfer.

Assume single or double transfers only, each embryo contributing at most one success, with no additional information about pairing. For E embryos across N transfers there are E−N double transfers. With Y successes, at least max(ceil(Y/2), Y−(E−N)) transfers succeeded, and at most min(Y,N). Thus 40–49 tested and 27–53 comparison transfers could have succeeded. These conditional bounds do not account for embryo splitting or extra clinical records.

Replacing the embryo row in the endpoint-corrected analysis with each of the 270 possible count pairs yields pooled ratios of 1.132–1.307. The lower confidence limit ranges from 0.946 to 1.062. It crosses or touches one in 45 combinations. **All point estimates favour testing.** The 45 combinations are not equally likely patient histories and do not estimate a probability. The primary record needed is the number of transfers resulting in at least one live birth per arm.

## A row that checks out

[The 705-couple cohort, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840415/) reports cumulative births separately by age. Combining the strata reproduces 224/476 versus 96/229 exactly. Its first-time birth counts would instead give 179/476 versus 77/229. The match establishes which outcome was taken, without addressing confounding.

The [audit](pool_units.py) pins the three XML sources, checks arm order and the relevant cells against the review, and reruns the synthesis. [Lean](PoolUnits.lean) verifies the donor sums and necessary pairing inequalities. [Tests](test_pool_units.py) exhaustively check the feasible counts through six transfers. The source comparisons were selected after inspecting the review. This is a partial audit of one synthesis. It does not estimate error prevalence.

[Earlier forest plots](plot_links.md) trace the donor counts and a separate exchange of trial labels.
