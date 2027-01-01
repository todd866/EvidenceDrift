# When does a quality filter make all the evidence disappear?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRISKWIDE.md). Please use public evidence only.

In nine of 49 comparisons, one review's selective-reporting judgements left evidence to analyse and the other review's judgements left none. **Only one comparison crossed the statistical significance threshold when both filters returned estimates.** It was the [Khan example](RISKGATE.md) that motivated this wider check. We found no additional crossing.

A comparison here means one drug pair, outcome and workbook. Four outcomes from one trial can produce four rows. These are repeated views of a small set of studies. The nine disappearances come from just three drug pairs.

| Result of switching the review supplying ratings | Lancet workbook | NICE B1 |
|---|---:|---:|
| Same nonempty trial set | 19 | 11 |
| Both filters leave no trials | 1 | 0 |
| Only one filter leaves trials | 7 | 2 |
| Different trial sets, both nonempty | 4 | 5 |
| Total before applying the filter | 31 | 18 |

The [fluvoxamine review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4171125/) rates Clerc, Nemeroff and Rossini high risk for selective reporting. Switching to the comparator reviews retains Clerc for three outcomes against milnacipran and Nemeroff and Rossini for four against sertraline. In NICE, the [escitalopram review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) excludes Burke while the [citalopram review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4204633/) retains it. That changes whether either withdrawal outcome can be estimated in the matched subset.

Of the nine comparisons with different nonempty sets, just one point estimate changed sides. For remission on duloxetine relative to escitalopram, the Lancet counts give 1.003 (0.858–1.172) with three trials and 0.866 (0.589–1.273) with Khan alone. Both intervals include equal remission. No comparison produced statistically significant findings in opposite directions.

## Even when the reviewers agree, what counts as remission?

Both filters retain Yevtushenko 2007. For escitalopram 10 mg versus citalopram 20 mg, the two workbooks agree on 103 and 90 responses. The remission contrast depends substantially on the source.

| Six-week trial | Escitalopram | Citalopram | Risk ratio (95% CI) | Difference |
|---|---:|---:|---:|---:|
| [Lancet v2](https://doi.org/10.17632/83rthbp8ys.2), DATA 345–346 | 97/109 | 55/110 | 1.78 (1.46–2.17) | 39.0 points |
| [NICE B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871), Primary endpoint outcomes 665 | 89/109 | 31/110 | 2.90 (2.12–3.96) | 53.5 points |

The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/18158074/) reports 108 assessed in each of these two arms. Its remission percentages of 89.8% and 50.9% uniquely imply 97 and 55 under ordinary rounding of crude rates. The response percentages likewise recover 103 and 90. The table above uses the randomised denominators from the workbooks throughout.

NICE records a MADRS cutoff of 10. The Lancet workbook groups cutoffs of 10, 11 and 12 under one label. If a stricter threshold alone accounts for the discrepancy, eight escitalopram and 24 citalopram participants must fall between the thresholds. The grouped label cannot establish that explanation. We need the original score distribution or the extraction trail before calling either count erroneous. The Lancet workbook also labels these rows eight weeks despite the six-week trial. Both durations pass the acute window used here.

## Design and limits

The [code](riskwide.py) starts from [20 shared study labels in seven Cochrane reviews](RISKPAIR.md). It links 17 directly to Lancet and 12 to NICE, of which nine NICE records fall within 6–12 weeks. It omits uncertain aliases and the split Schoemaker record. For Burke it adds the two escitalopram dose arms once and keeps one comparator. No trial outside this matched set enters either filter. Empty means empty within that set only.

For each source we use response, remission, all withdrawals and adverse-event withdrawals. We require an available selective-reporting judgement in each review and positive integer event and nonevent counts in both arms. We exclude high risk and retain unclear or low risk. Grouping the trials this way is hypothetical. It does not reproduce a guideline or assert that all trials share the same clinical estimand.

The estimates use inverse-variance common-effect log risk ratios and normal 95% intervals with randomised denominators. The script prints the underlying study labels and both retained sets, checks workbook and XML hashes through [riskgate.py](riskgate.py), and compares unrounded values with one. It does not estimate the prevalence of bias in psychiatry. A useful system should distinguish no matching trial, no recorded outcome and no trial surviving a particular judgement.
