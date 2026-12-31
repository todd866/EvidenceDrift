# How 78% reached a Medicare Advantage policy

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGUIDED_POLICY.md). Please use public evidence only.

[UnitedHealthcare, MMP391.17, effective 1 September 2026, p. 15](https://ams-gateway.uhcprovider.com/content/dam/provider/docs/public/policies/medadv-mp/pharmacogenomics-testing.pdf#page=15) summarises the relative gains from pharmacogenomic antidepressant prescribing as 20–49% for response and 41–78% for remission. It also discusses substantial limitations. The same ranges appear in the abstract of [Tesfamicael et al. 2024](https://doi.org/10.3389/fpsyt.2024.1276410).

Follow the **78%** back through [their Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11289719.1/fpsyt-15-1276410-g002.jpg). The review plots odds ratios and risk ratios together, with labels. Both upper endpoints come from **odds ratios** in [Ielmini et al. 2022, Figures 2–3, p. 5](https://www.michelemattia.ch/_files/ugd/e6ff19_c480b92a27ee4fafb33aa56d9397de23.pdf#page=5). The prose describes how much more likely the outcomes were. The underlying counts let us measure the difference between those statements.

## Same cells, different question

We transcribed both plots and calculated fixed-effect Mantel–Haenszel estimates. Parentheses give nominal 95% intervals. Keeping all six rows reproduces the published odds ratios. It also inherits their dependence problem.

| Outcome | Printed rows, odds ratio | Same rows, risk ratio | Risk ratio retaining GUIDED once |
|---|---:|---:|---:|
| Response | 1.49 (1.29–1.73) | 1.32 (1.19–1.46) | 1.27 (1.12–1.43) |
| Remission | 1.78 (1.50–2.10) | 1.48 (1.31–1.66) | 1.40 (1.23–1.59) |

For remission this produces **47.6% higher pooled risk** on the same cells and **39.9%** after the row omission. The latter is a sensitivity analysis of one source. Other reviews in the figure report risk ratios as high as 1.74. Substituting 40% as the upper limit across the entire literature would be wrong.

Why the change? Write each trial's event and nonevent cells as (a,b) guided and (c,d) control, total N. The pooled odds ratio uses A = Σ(ad/N) divided by B = Σ(bc/N). The pooled risk ratio adds C = Σ(ac/N) to both sums. When A > B > 0 and C > 0, (A+C)/(B+C) is strictly between one and A/B. This calculation requires no assumed baseline risk. Neither pooled quantity gives a particular patient's probability.

## One trial appears twice

The plots enter Greden and Thase as separate studies. [Greden](https://www.psychiatry.wisc.edu/wp-content/uploads/2026/01/Impact-of-pharmacogenomics-on-clinical-outcomes-in-major-depressive.pdf) reports 560 and 607 per-protocol completers. [Thase](https://www.psychiatrist.com/jcp/utility-of-combinatorial-pharmacogenomics-in-depression/) analyses a subgroup of the same GUIDED trial. Of 760 and 781 baseline participants, only **439 and 473** met the interaction criterion. The [week-eight subgroup](https://genesight.com/wp-content/uploads/2026/01/GeneSight-HCP-Clinical-research-summary.pdf) has 357 and 430.

* The meta-analysis gives Thase 760 and 781. Multiplying those full denominators by [the subgroup percentages](https://pubmed.ncbi.nlm.nih.gov/31721487/) of 27.0%, 19.0%, 18.2% and 10.7% and dropping fractional parts yields **all four** plotted counts, 205, 148, 138 and 83. This is a possible reconstruction. Extraction records would be needed to establish how it happened.
* Within the common baseline arms the two completer samples must share at least 560 + 357 − 760 = 157 guided and 607 + 430 − 781 = 256 controls. The **413 minimum** concerns source populations. It does not count duplicated outcomes. Removing Thase drops 1,541 nominal denominator entries, far more than the demonstrated minimum overlap.
* Removing that row alone leaves odds ratios of 1.45 for response and 1.73 for remission. Even additionally omitting the largest remaining remission row, Bradley, leaves a remission risk ratio of 1.40 (1.13–1.74). The positive direction survives. This does not validate every remaining input, common-effect assumption or product.

## What reached practice?

This documents a specific numerical interpretation travelling from a forest plot through a review into a payer's evidence summary. The policy has separate coverage criteria. We found no demonstration that the wording determined a coverage decision, prescription or patient outcome. [PRIME Care](PRIME_PATHS.md) separately illustrates why first remission and staying well need different data.

[Python](guided_policy.py) contains every transcribed cell and computes both measures. [Lean](GuidedPolicy.lean) checks the conditional overlap bound, rounding incompatibility and ratio algebra. Run `python3 guided_policy.py` and `lean GuidedPolicy.lean` here. R metafor 5.0-1 rma.mh agreed to four decimals for the main comparisons. The original Ielmini and policy PDF SHA-256 hashes respectively were `0ba021961a62bda61b6cbbcfc09328fef3152056a3e91b00907dd2a7e14e029d` and `4877a92203e1e747d20851aff11dae02ac4d7e2edd0d0471bb8ec30a5feb2135`. The policy URL may rotate.
