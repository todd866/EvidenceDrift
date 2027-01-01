# Does the postpartum depression review agree with itself about diphenhydramine?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBAYESFLAGS.md). Please use public evidence only.

[Mishra et al.](https://pubmed.ncbi.nlm.nih.gov/42528340/) highlight two drugs for preventing postpartum depression. For one of them, the answer to whether the 95% credible interval excludes zero depends on which page you read.

| Prevention comparison | Table 3A, p. 458 | Figure 4A, p. 460 and abstract |
|---|---:|---:|
| Diphenhydramine versus placebo | −1.36 (−2.53 to **+0.19**) | −1.4 (−2.5 to **−0.20**) |
| Trazodone versus placebo | −1.56 (−2.72 to −0.4) | −1.6 (−2.7 to −0.41) |

These are standardized mean differences. [Table 3A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13429777/#d69e6321) gives column relative to row. It prints placebo against diphenhydramine as 1.36 (−0.19 to 2.53). Reversing the comparison negates the estimate and swaps and negates the endpoints. **Neither reversal nor ordinary rounding can change +0.19 to −0.20.** Trazodone already faces the desired direction.

I checked the rendered [article PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429777.1/PMC13429777.1.pdf) and compared all 24 placebo contrasts. Only diphenhydramine changes zero inclusion. A stray minus sign in the table could explain the discrepancy. The figure and prose agree, but neither independently reproduces the model. The posterior summaries before typesetting would settle which interval the authors obtained.

## What evidence supports both drugs?

[Table 1, row 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC13429777/#T1) lists both in the same three-arm trial, with 18 participants on trazodone, 19 on diphenhydramine and 17 on placebo. No other row lists either drug. [Khazaie et al.](https://pubmed.ncbi.nlm.nih.gov/23993464/) enrolled pregnant women with insomnia and reported lower depressive symptom scores two and six weeks after delivery. The two comparisons share a placebo group. Counting them as independent replications would be wrong.

Even a corrected interval would leave a second question open. A shift in symptom scores among women with insomnia does not establish how many cases of diagnosed postpartum depression would be prevented in a general antenatal population. The review itself calls the findings hypothesis-generating. An evidence system should retain that qualification, the shared trial, population, outcome and time points alongside the estimates.

## What the automated screen got right and wrong

We revisited the six remaining papers from [the original screen](LEAGUECHECK.md). All six used Bayesian methods. In 14 flagged table halves, [the checker](bayesflags.py) parsed 591 intervals. Five triggered an ordering or containment check, all in the postpartum prevention table. The DHA versus DHA plus AA entry gives −0.02 with limits 1.07 then 1.0, in descending order. Four further estimates lie outside ordered limits. An asymmetric posterior can place a mean outside a central interval. These are reasons to inspect the output. The placebo discrepancy was found separately by comparing the figure with the table.

For each of 300 prevention contrasts we also took the median of 23 two-step estimates via other interventions. In 22 cells the printed value differed from this median by over 0.08 but came within 0.03 after sign reversal. For example, the diphenhydramine row and HN001 column give −1.13 versus +1.13 via the median path. These exploratory cutoffs were chosen after inspection. Paths share cells and the 22 candidates are neither independent nor verified corrections.

The other five reviews had no reversed limits or estimates outside their intervals in the selected halves. They cover [psychotherapies](https://doi.org/10.3389/fpsyt.2023.1189970), [bipolar depression](https://doi.org/10.1192/j.eurpsy.2024.25), [exercise](https://doi.org/10.3389/fpsyg.2026.1847609), [antipsychotics](https://doi.org/10.1186/s12888-021-03220-3) and [anti-inflammatory agents](https://doi.org/10.3389/fphar.2021.691200). Their initial arithmetic flags alone establish no error.

For example, suppose equally likely draws of three positive treatment values are (1,1,1) and (4,2,1). The mean adjacent ratios are both 1.5. Their product is 2.25, yet the mean end-to-end ratio is 2.5. Likewise, adjacent differences (0,1), (1,0), (1,1) have medians 1 and 1 while the median sum is 1. Coherence at every draw can disappear in a summary table. Arithmetic tests need the estimator and scale.

## Reproduction boundary

The companion script imports the original leaguecheck parser and reads six PMC XML files by accession. Figure 4A's two intervals excluding zero were transcribed visually. The script checks those against the table and reports every unmatched zero classification. It does not fit a new network model. This selected set cannot estimate an error rate for psychiatry.

PMC13429777 version 1 PDF SHA-256 `f5edee17fc9c53e6fbab4a310356a71480bdad22d2a309b3ea1df3c1a0e4716f`. XML used for the table SHA-256 `e775f76d41696187e59725d8cec0057559b033eeacd86135c899dd79b1a84e1a`.
