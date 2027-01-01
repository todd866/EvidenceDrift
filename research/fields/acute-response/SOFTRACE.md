# How did three depression scale points become a large effect?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSOFTRACE.md). Please use public evidence only.

In [Cochrane review CD014722.pub2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/), **six of 27 continuous estimates** differ in unit or signed value between the summary-of-findings cells and their corresponding analysis tables. All six occur in the child comparisons (6/15). The adult comparisons agree on these fields (12/12). This is one review. The rows share reporting conventions and do not provide independent evidence of an age effect.

## Depression and anxiety

For child depression, Analysis 4.6 gives means of 47.45 and 50.49 on the Reynolds Adolescent Depression Scale-2, SDs of 7.95 and 10.94, and 80 children per group. Subtraction gives **−3.04 points**. Dividing by the pooled SD and applying the small-sample correction gives **Hedges’ g ≈ −0.32**.

The abstract calls this a mean difference. The Results narrative calls it a standardized mean difference. Summary table 4 uses both MD and SD in the same cell and labels the effect large. The review specifies 0.8 as its large standardized effect benchmark. The reconstructed magnitude falls below that threshold. The same table describes a slight reduction and gives low certainty. A reader extracting the magnitude label would take away a different message from one reading the cautious prose.

The anxiety row in that table puts the estimate outside its own interval. Its narrative and forest plot agree with each other.

## All six discrepancies

Values below preserve the plots' coding. Standardization is a sensitivity calculation using the displayed arm data. It does not establish patient importance.

| Analysis and outcome | Summary cell | Analysis MD [95% CI] | Replayed g |
|---|---|---|---:|
| 4.6 Universal, depression | MD with SD suffix | −3.04 [−6.00, −0.08] | −0.32 |
| 4.8 Universal, anxiety | +2.77 | −2.27 [−3.13, −1.41] | −0.77 |
| 5.1 Selective, quality of life | +1.10 | −1.10 [−3.32, +1.12] | −0.18 |
| 5.2 Selective, functioning | +0.02 | −0.02 [−0.09, +0.05] | −0.05 |
| 6.3 Indicated, quality of life | SMD −0.65 | −0.65 [−2.09, +0.79] | −0.14 |
| 6.11 Indicated, distress/PTSD | SMD +0.24 | +0.24 [−1.28, +1.76] | +0.03 |

Quality-of-life values in 5.1 and 6.3 appear negated in the plots. Restoring a natural scale direction could explain a sign change in 5.1, but would also require reversing the limits to [−1.12, +3.32]. The original limits remain in the summary. We count representation conflicts, without inferring that each reverses clinical advice.

## Audit method

The [checker](softrace.py) matches all six summary tables' numeric MD and SMD rows to 0–1 month analyses by comparison and outcome, before looking at numbers. Trial counts, participant counts and both signed interval endpoints agree in all 27. Three rows differ in their signed estimate and three carry conflicting unit labels. We did not grade the free-text comments systematically or check binary outcomes.

The checker independently reads the arm columns from [PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/pdf/CD014722.pdf) pages 470, 471, 474, 475, 480 and 484. Raw inverse-variance calculations reproduce every flagged analysis and its interval. Each two-study calculation has Q below one, so the DerSimonian–Laird variance estimate is zero. The calculations use nominal counts and do not resolve cluster adjustment or other upstream design issues. See the [PTSD reconstruction](CPSSUNIT.md) for the sensitivity to clustering.
