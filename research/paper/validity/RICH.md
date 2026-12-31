# What did the second haemorrhage trial confirm?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FRICH.md). Please use public evidence only.

We followed case 4 from the [reader pilot](READING.md) after noticing an arithmetic discrepancy. This is a selected example. The two trials studied remote ischaemic conditioning after intracerebral haemorrhage. Their imaging results point in the same direction. Neither demonstrated improved function.

## What can be reproduced from the first abstract?

The [registry](https://clinicaltrials.gov/study/NCT03930940) names treatment-emergent adverse events over seven days. The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/33739197/) reports no early neurological deterioration and no events attributed to conditioning. An unrelated event can still be treatment-emergent. Both readers retained a partial match.

The abstract gives a control-minus-treatment relative oedema difference of 0.25 with 95% limits 0.39–0.47. The lower limit exceeds the estimate. Assuming independent groups of 20 and treating the reported spreads as standard deviations, 2.02 ± 0.27 versus 1.77 ± 0.39 gives a Welch interval of 0.034–0.466 (p = 0.024). A pooled analysis gives 0.035–0.465 (p = 0.024). Both are compatible with a dropped zero or similar transcription error. We cannot recover the intended limit, locate the error in the publication process or infer misconduct.

A positive check matters here. The reported resolution percentages give a 7.33 point contrast (approximate interval 1.47–13.19, p = 0.016), close to the authors’ 7.3 (1.51–13.16, p = 0.015). The abstract prints follow-up minus baseline while reporting positive resolution for shrinking volumes. Check the sign convention before pooling. Ninety-day functional scores of 0–3 occurred in 13/20 versus 12/20. The authors explicitly left functional benefit open.

## The harder test

[RICH-2, Table 2 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13092074/) used a sham comparator in 20 Chinese centres and a stricter 90-day modified Rankin threshold of 0–2. Direct pooling with the pilot would conflate thresholds. Among 203 versus 208 imaged participants retained, the adjusted additional reduction in haematoma volume was 2.04 mL (95% CI 1.45–2.62). The derived resolution percentage favoured conditioning by 14.07 points (11.21–16.94). That percentage was post hoc. Secondary tests lacked multiplicity correction.

Of 229 per arm, 26 versus 21 were excluded from imaging analysis. These included 8 versus 3 expansions and 2 versus 9 surgeries. Selection after allocation could affect the contrast. As a stress test, suppose the excluded treatment group averaged x mL less reduction than retained peers, and the excluded sham group x more than theirs. The crude mean advantage becomes 2.32 − 47x/229 mL, reaching zero at x ≈ 11.3 mL. This hypothetical offset neither estimates missing values nor resolves what volume after surgery should mean.

Functional independence occurred in 156/229 versus 163/229 (adjusted RR 0.97, 95% CI 0.87–1.08). The crude difference was −3.06 percentage points (approximate Wald interval −11.47 to +5.36). Recoding all five imputed outcomes can shift that point estimate by at most 2.18 points. Its direction survives missingness alone. Sampling uncertainty still allows benefit or harm.

[Calculations](rich.py) use rounded published summaries. The comparison cannot establish mediation, validate a surrogate across treatments or determine which individual benefited. An AI selecting therapy on the scan alone would be substituting a different objective for independence.
