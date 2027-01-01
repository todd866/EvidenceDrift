# Does the binge-drinking result survive missing follow-up?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCAPDRINK.md). Please use public evidence only.

**The answer depends on which analysis of one trial enters the review.** The [school prevention meta-analysis](https://doi.org/10.3390/bs16091498) reports lower odds of binge drinking across three trials. Replacing its most heavily weighted row with the same trial’s published multiple-imputation result moves the pooled 95% interval across one. The point estimate still favours prevention.

## Where the evidence changes

[Debenham et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8789601/#t0015) supplied 51.8% of the weight in [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13603272.1/behavsci-16-01498-g003.webp). Among 950 baseline respondents, six-month retention was 51% in intervention schools and 68% in controls. The authors report that higher-risk students were more likely to be missing. COVID-era scheduling affected data collection. The direction of bias cannot be read off those rates.

The same question about five or more drinks on one occasion in the last six months yielded weekly and monthly indicators. The review estimate matches the weekly point estimate. The trial also published [Appendix B, Table B1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8789601.1/mmc2.docx), using 20 imputed datasets per outcome. Holding the other two trial inputs fixed and refitting the random-effects model gives the following results.

| Debenham input | Trial OR (95% CI) | Pooled OR (95% CI) | Approximate p |
|---|---|---|---:|
| Review Figure 3 | 0.38 (0.15–0.98) | 0.32 (0.16–0.64) | .0011 |
| Weekly, trial Table 3 | 0.38 (0.15–1.01) | 0.32 (0.16–0.64) | .0011 |
| Weekly, imputed | 0.85 (0.17–4.26) | 0.38 (0.13–1.07) | .067 |
| Monthly, trial Table 3 | 0.61 (0.31–1.18) | 0.41 (0.18–0.95) | .037 |
| Monthly, imputed | 1.15 (0.39–3.42) | 0.47 (0.14–1.59) | .225 |

The weekly comparison isolates the missing-data choice. Moving to monthly changes the outcome itself. The review’s weekly upper limit of 0.98 and the trial’s 1.01 fall on opposite sides of one. That discrepancy alone barely moves the pool. The appendix also warrants checking. Its weekly p of .59 differs from the normal-reference value of about .84 implied by its odds ratio and interval width. We used the printed interval, without inferring an SE from that p. The actual fitted model output is needed to reconcile them.

## What the other rows measure

[Slade et al., Table 3](https://doi.org/10.1016/j.invent.2023.100648) modelled change in any heavy episode in the previous year. Using the trial’s group-by-time coefficient and SE instead of the review’s rounded inputs leaves the imputed weekly sensitivity interval spanning one (0.14–1.06). [Teesson et al.](https://doi.org/10.1016/S2589-7500(19)30213-4) reported a 30-month estimate for heavy episodic drinking. These trials cannot jointly identify one common weekly event probability.

The broader [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13603272.1/behavsci-16-01498-g002.webp) combines high monthly consumption, [Haug’s AUDIT-C threshold](https://doi.org/10.2196/26951), any drinking and change in drinking odds. The review acknowledges these differences. Its pooled OR of 0.56 (0.37–0.86) becomes 0.61 (0.38–0.99) when the imputed high-consumption estimate replaces Debenham’s original row. This interval stays below one.

## Recalculation and limits

The [replay](capdrink.py) uses the plots’ log odds and standard errors, DerSimonian–Laird heterogeneity and normal intervals. For substituted odds ratios it approximates SE from the log interval width divided by 3.92. A separate small-sample sensitivity uses a t reference with k−1 degrees of freedom and a modified Knapp–Hartung variance floor. Even with the original rows its intervals span one for both figures (0.26–1.21 and 0.07–1.44). This is a sensitivity analysis with just four and three studies.

These checks establish dependence on reasonable analysis choices. They cannot recover unobserved responses or determine which missingness assumptions hold. The primary trial disclosed the problem. A reader of the pooled headline alone would miss how much the conclusion depends on it.
