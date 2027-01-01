# Which symptoms carry mirtazapine’s advantage?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRTWEIGHTS.md). Please use public evidence only.

At six weeks, five Hamilton depression items account for more than the entire summed advantage of mirtazapine over SSRIs. The same five symptoms carry only part of its advantage over placebo. **The choice of comparator changes how much the clinical question depends on the scoring rule.**

[Hieronymus et al. (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576391/) identified the role of sleep, appetite and weight. They describe the abbreviated scale as a follow-up analysis prompted by the item results. Our contribution is to locate that choice among every possible five-item omission and test whether the direction survives the two published analysis methods.

## How exceptional is that particular choice?

From the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx), take the estimated difference for each of 17 symptoms, mirtazapine minus comparator. Negative means lower symptom scores on mirtazapine. At each visit, sum every set of 12 distinct items with equal point weights. There are 6,188 such sets.

For SSRIs, omitting sleep items 4–6, appetite item 12 and weight item 16 gives the **least favourable sum for mirtazapine at every visit** (days 7, 14, 21, 28 and 42). At six weeks the five items contribute −0.73940 points and the other twelve +0.05177. Only one other omission yields a positive sum, +0.00064, when somatic anxiety replaces appetite among the omitted items. Giving the five items just over 7% of their original weight while leaving other weights fixed restores the negative sign.

The authors' refitted 17-item scale favours mirtazapine by 0.7118 points (p = .0114). Their abbreviated model finds no significant difference across visits. Their individual depressed-mood contrast favours SSRIs by 0.1289 points (p = .0028) at six weeks. Sleep and appetite improvements can themselves matter to patients. The ranking of omissions establishes neither intent nor the right weight to give them.

## Does a second analysis preserve direction?

The first analysis uses six-week mixed-model estimates. The second uses the workbook's endpoint analysis of covariance with last observation carried forward. Model, inclusion and observation timing can differ. Each row compares the same 6,188 item sets across these analyses.

| Comparator | Both favour mirtazapine | Both favour comparator | Opposite signs |
|---|---:|---:|---:|
| Placebo | 6,188 | 0 | 0 |
| SSRIs | 6,186 | 1 | 1 |
| Venlafaxine | 3,266 | 0 | 2,922 |
| Amitriptyline | 0 | 6,188 | 0 |

For venlafaxine even the clinically motivated twelve-item sum changes sign, from +0.854 to −0.159. The fitted full-scale six-week difference is uncertain (−0.3004, p = .7019). For placebo the corresponding twelve-item sums are −1.964 and −1.699. Against SSRIs they are +0.052 and +0.031.

These are overlapping arithmetic contrasts from published, separately fitted models. They are neither independent replications nor validated scales. Sums can differ from a refitted total because item models have different adjustments and missingness. Covariances are unavailable. No p-values for constructed sums, probabilities of treatment superiority or frequencies of researcher behaviour follow from the counts.

## What would a machine misread?

Of 980 workbook rows, 136 use just two very small p-values (115 at 10⁻⁸, 21 at 10⁻⁷). All 136 are consistent with the figure legend's p < .0001 category. In 112 rows the literal value differs by more than tenfold from a two-sided t calculation even allowing ±.005 around the printed t. Treating these numbers as threshold codes is consistent with the evidence. Recalculating from estimates and standard errors preserves all 980 decisions at .05.

## Where this reaches practice

The [CANMAT update, section 3 and Table 3.5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11351064/) lists mirtazapine among eight agents with evidence of relatively favourable response, describes small comparative differences and advises considering clinical presentation, tolerability and patient preferences. It predates this item analysis. Response rates cannot be recalculated from these mean contrasts. This audit supplies no evidence that the guideline changed.

The [2026 quality-of-life analysis](MIRTGRID.md) cites the 2024 work and explicitly uses a subset of its trials. It adds a different outcome, without supplying independent replication in new participants. A system combining these papers should retain the trial overlap and keep a claim about symptom totals separate from one about patient-rated quality of life.

[Reconstruction and source hashes](mirtweights.py) use only public aggregate results.
