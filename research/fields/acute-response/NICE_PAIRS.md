# Three responder counts change a NICE subtotal. Does the conclusion change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNICE_PAIRS.md). Please use public evidence only.

In [NICE NG222 evidence review A, Figure 58](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=236), replacing three trial rows with their counterparts from the [2018 Lancet review workbook](https://doi.org/10.17632/83rthbp8ys.2) takes the secondary-care SSRI versus tricyclic response comparison from p = 0.0568 to p = 0.0298. The risk ratio moves only from 0.932 to 0.925. **The test of whether the effect differs between primary and secondary care stays above 0.05 in all eight combinations.** That is the [question NICE addressed](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=171).

## Matching the records

Six of the [ten amitriptyline–fluoxetine IDs](END_RANK.md) match Figure 58 by citation and both randomised totals. De Ronchi, Keegan and Ontiveros Sánchez agree on response counts. The other three differ as follows, fluoxetine first.

| Trial | NICE | Lancet workbook | What we can check |
|---|---|---|---|
| Demyttenaere 1998 | 22/35 vs 17/31 | 22/35 vs 18/31 | The [abstract](https://pubmed.ncbi.nlm.nih.gov/9988362/) gives 58.1% on amitriptyline, consistent with 18/31. |
| Fawcett 1989 | 9/20 vs 7/20 | 8/20 vs 7/20 | The workbook flags both response counts as imputed. |
| Marchesi 1998 | 40/67 vs 51/75 | 45/67 vs 59/75 | The [abstract](https://pubmed.ncbi.nlm.nih.gov/9930635/) confirms both arm sizes. It does not resolve the responder counts. |

Different definitions, time points, sources or imputation rules could explain the discrepancies. The substitutions test sensitivity. They do not establish which extraction is correct or that NICE used the Lancet workbook.

## What survives the substitutions

[Code](nicepairs.py) checks both source hashes and uses a manual transcription of Figures 58 and [76](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=246). All four subgroup totals match for participants and events in both arms. We combine log risk ratios by inverse variance at the reported zero between-study variance, holding it fixed for sensitivity tests. We test subgroup differences using independent subgroup variances. These calculations reproduce the printed subtotal intervals and interaction p-values to display precision.

* Replacing Marchesi alone yields p = 0.0356 in secondary care. Five of eight combinations fall below 0.05. These are dependent scenarios with no probability weights.
* The primary versus secondary care interaction ranges from p = 0.109 to 0.136. Inpatient versus outpatient ranges from 0.309 to 0.347. The figures reuse trials. They cannot count as independent replications. Failure to detect an interaction cannot establish equivalence.

## Can the original reports recover response with retention?

The sources checked did not resolve the joint counts for the ten-trial comparison. [Judd 1993](https://journals.sagepub.com/doi/10.3109/00048679309072123) has an internal discrepancy. Its abstract lists 56 completions and arm counts summing to 46. Workbook rows 439–440 support 46 by subtraction from 58 randomised. The workbook flags both response counts as imputed. A typographical error is plausible.

A separate five-week trial in NICE, [Beasley 1993b](https://pubmed.ncbi.nlm.nih.gov/8263311/), shows why the denominator matters. The abstract's response and remission percentages among people treated for at least four weeks uniquely fit 28 and 11 of 60 on fluoxetine versus 35 and 15 of 53 on amitriptyline, assuming common denominators within arms, one-decimal rounding and inclusion of all completers. NICE [Figures 57–58](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=235) use those numerators over 65 and 71 randomised. The amitriptyline response advantage falls from 19.4 to 6.2 percentage points by this change alone. The authors themselves distinguish the subset from the full sample.

Only 57 and 47 completed five weeks. If these are subsets of the four-week populations, between 25 and 28 fluoxetine responders and 29 to 35 amitriptyline responders could have completed. On randomised denominators, the joint advantage therefore ranges from −2.2 to +10.8 percentage points. This bound concerns the reconstructed subset response and study completion. It cannot identify an individual's outcome.
