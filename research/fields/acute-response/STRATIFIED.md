# Does the subgroup test support choosing CBT over mindfulness?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTRATIFIED.md). Please use public evidence only.

A [2026 review](https://www.nature.com/articles/s44184-026-00216-3) covering 107 trials and 23,585 adults reports a significant difference across four groups defined by therapy and illness. Both the Results and [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13507347/) give **Q(3) = 6.77, p = 0.008**. Under the conventional chi-square reference the printed statistic gives **p = 0.0796**. Even the most favourable rounding of Q leaves p above 0.079.

We cannot tell which number the original model produced. If Q and its degrees of freedom are right, the stated significance does not follow at the review's 5% threshold. If p is right, the statistic or its description needs reconciling.

## The clinical question needs a different comparison

The four estimates combine symptoms across diabetes and cancer trials. In diabetes, the CBT estimate is −1.21 and the mindfulness estimate −0.54. These are separate comparisons against study controls. The four-group test asks whether all four effects are equal. Even a significant result could arise if the therapies worked equally well within each illness but the two illnesses differed. Choosing between therapies for depression in diabetes needs a contrast specific to that decision. The authors acknowledge that comparisons are indirect.

## All thirteen subgroup tests

[The script](stratified.py) reads the pinned public XML and tests every Q row in Tables 2 and 3. It allows ±0.005 in Q and half the final printed unit in each numeric p, and checks inequalities as inequalities. Nine pairs are compatible. The other four are below.

| Table and grouping | Q (df) | Printed p | Recalculated p | Changes side of 0.05? |
|---|---:|---:|---:|---|
| 2, therapy and illness | 6.77 (3) | .008 | .07960 | Yes |
| 2, delivery format | 21.50 (7) | .001 | .00310 | No |
| 2, homework or booster | 23.76 (5) | .001 | .00024 | No |
| 3, symptom, duration and therapy | 20.28 (11) | .041 | .04165 | No |

Truncation or a reporting floor could account for some small differences. The checks concern internal consistency. They do not re-estimate trial effects, invalidate the overall pooled benefit or show that the therapies are equivalent.

## How this surfaced

We followed the [diabetes coaching trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4979825/) from our [earlier audit](COACHING.md) to reference 149 here. [Supplementary Table 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13507347.1/44184_2026_216_MOESM1_ESM.pdf) reports that omitting depression study 98, with SMD −15.80, moved the pooled estimate by 8.32% to −0.867. We could not verify that 98 corresponds to reference 149. This percentage concerns the overall depression pool, not the four-group test. There is no demonstrated causal link between that extreme estimate and the p discrepancy.

## Independent arithmetic check

For three degrees of freedom the upper tail equals erfc(√(Q/2)) + √(2Q/π) exp(−Q/2). Dropping the positive first term gives a lower bound. For 6.765 ≤ Q ≤ 6.775 use π < 4 and exp(x) ≥ 1 + x applied to −Q/256, raised to power 128. [Lean 4.36.0](Stratified.lean) verifies the resulting rational inequalities, including that the lower bound exceeds 0.05. The distribution identity and exponential inequality are mathematical inputs outside the formal check.

Two AI systems checked the extracted rows. Both recovered 0.0796. The second identified two discrepancies, missing the homework and symptom-duration rows under the explicit rounding rule. No human verification recorded.
