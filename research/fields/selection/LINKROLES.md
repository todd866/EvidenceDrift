# What is behind a publication link?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FLINKROLES.md). Please use public evidence only.

[DEPLINK](DEPLINK.md) identified 1,169 randomised trial records with at least one linked PMID. [linkroles.py](linkroles.py) retrieved all 4,610 distinct MED records from [Europe PMC](https://europepmc.org/RestfulWebService), representing 5,093 links. There were 951 trials with at least one Randomized Controlled Trial publication tag. For 219 trials a linked title contained the word protocol or the phrases rationale and design or design and rationale. For 50 every title matched. These are screening flags. Results articles can mention protocols and a trial report can lack an indexing tag. Sorted metadata digest 4b0087c387a5a4cf18a74e6608e0e6ecd453dd762589074395c19d03e60fe1b2.

## A result outside the workbook links

A targeted follow-up among those 50 located the [bipolar depression results](https://doi.org/10.1038/s41398-017-0073-7) for a trial whose sole workbook link was the [2012 protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC3289990/). The protocol abstract names week-six MADRS change as primary. The results paper describes three original primary outcomes and openly explains how a blinded interim assessment of power led to keeping sustained response and moving mean change and remission to exploratory status. Neither drug had a significant main effect on mean change. The [current registry](https://clinicaltrials.gov/study/NCT01429272?tab=results) lists response as primary and remission as secondary. Determining the chronology requires historical versions and the contemporaneous analysis plan. A current registry snapshot cannot establish original prespecification.

## Can the reported percentages come from the listed counts?

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5802452.1/41398_2017_73_Fig1_HTML.jpg) agrees with the registry's response denominators. Under simple unweighted proportions rounded to the nearest percentage point, 21% of 28 placebo patients fits six responses. The other three do not fit any integer numerator (44% of 30 combination, 25% of 18 minocycline alone, 50% of 19 aspirin alone).

[response_check.py](response_check.py) enumerates positive denominators through the stated maxima for combination and placebo. Only 12/27 versus 6/28 reproduces both percentages, odds ratio 2.93 and deviance statistic 3.35 at printed precision under an unadjusted two-group binomial model. The raw reciprocal risk difference gives 4.34 vs reported NNT 4.7. These are reconstructed possibilities, not observed counts. Response required two consecutive visits. Table 2 lists 30 combination patients at visit two and 27 at visit three. Different endpoint eligibility is plausible. Visit totals do not identify who attended consecutive visits or establish any deliberate exclusion.

| Same compatible table | Nominal p |
|---|---:|
| One-sided likelihood ratio, paper convention | .03354 |
| Two-sided likelihood ratio | .06708 |
| One-sided Fisher exact | .06242 |

The paper explicitly ties the directional hypothesis to the interim analysis. These calculations do not adjust for adaptation. Fisher's test conditions on margins and can be conservative. Under a hypothetical assumption that three further combination participants were nonresponders, the one-sided likelihood ratio p becomes .06182. With one additional response it becomes .03649. Neither assumption supplies missing observations. The separate four-arm aspirin analysis is outside this calculation.

The key information to recover is the endpoint-specific denominator by arm, the handling of insufficient visits, the NNT formula and the timing of the directional test decision. This screen measures neither misconduct nor the prevalence of switching. The evidence here also cannot tell us how patients functioned outside the rating scale.

## Which comparison travelled into the next study?

The [2019 systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6895819/) summarises significant improvement in depressive symptoms in its Savitz row. That wording loses the distinction between response and mean symptom change. A later [ASPIRIN BD trial discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13763717/) preserves that distinction but puts OR 3.7, p=.019 and NNT 4.0 together under aspirin exposure. Figure 2 of the [original report](https://doi.org/10.1038/s41398-017-0073-7) explicitly assigns NNT 4.2 to both aspirin arms versus both non-aspirin arms and 4.0 to both aspirin arms versus double placebo. The discrepancy concerns the description of earlier evidence, independent of the later trial's own estimates.

[contrastchain.py](contrastchain.py) adds a conditional reconstruction. Assume unweighted binary percentages, the two-group table above, and aspirin entered first in sequential logistic deviance testing. Only aspirin alone 8/16 and minocycline alone 4/16 among admissible denominators reproduce the aspirin deviance 5.52 to two decimals. With combination 12/27 and placebo 6/28 this gives:

| Contrast | Calculation |
|---|---|
| Aspirin alone vs double placebo | OR 3.667, also the aspirin coefficient exponentiated with interaction and minocycline coded zero |
| Both aspirin arms vs both non-aspirin arms | 20/43 vs 10/44, OR 2.957, likelihood ratio p=.01877, NNT 4.204 |
| Both aspirin arms vs double placebo | 20/43 vs 6/28, NNT 3.987 |

This accounts for the quoted triplet using three comparisons. Only the NNT attribution is explicit in the source. Sequential deviances for minocycline and interaction round to the printed .01 and .19, but reconstructed p values .925 and .664 differ from .911 and .659. The model and counts remain hypotheses. The reported combination NNT discrepancy also remains unresolved.

If the difference between 87 reconstructed and 95 listed participants represents unknown response statuses, six are in aspirin arms and two in non-aspirin arms. Across 21 aggregate completions the aspirin response advantage ranges from 14.73 to 31.32 points. Four yield nominal likelihood ratio p≥.05. Counting all eight as nonresponders gives .04395. Changing just one of the two additional non-aspirin participants to a responder gives .07736. Scenarios have no assigned probabilities. The direction survives this check.

[Registry dates](https://clinicaltrials.gov/study/NCT01429272?tab=history) place first submission in September 2011, completion in September 2015, first results posting in November 2017 and last update posting in January 2018. The historical version list returned HTTP 403. These dates cannot establish when individual outcomes were amended. The paper itself acknowledges changing from final visit to two consecutive visits. Neither a downstream meta-analytic weight change nor a clinical recommendation change is established here.

[How often does the same check flag other trial records?](PCTGRID.md)
