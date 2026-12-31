# Did younger adults have the same risk?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVIL_TRACE.md). Please use public evidence only.

The [2022 clinical review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9206504/) says the age groups did not differ significantly in suicidality or suicidal behaviour. Reference 55 is a [2017 pooled analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5540350/). The inference starts there. Its Results suggest younger age was not a risk factor. The odds ratios in [Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4091/5540350/b8f03d2713f3/yic-32-281-g005.jpg) compare vilazodone with placebo within age bands. Read down the bars instead to compare age groups within treatments.

| Overall C-SSRS 1–10 during treatment | 18–24 | ≥25 | Younger/older odds ratio | Fisher p |
|---|---:|---:|---:|---:|
| Depression, placebo |31/80 (38.8%)|159/685 (23.2%)|2.09|.0038|
| Depression, vilazodone |33/122 (27.0%)|177/934 (19.0%)|1.59|.0403|
| Anxiety, placebo |6/79 (7.6%)|56/539 (10.4%)|0.71|.550|
| Anxiety, vilazodone |9/105 (8.6%)|61/741 (8.2%)|1.05|.851|

[Reconstruction](vil_trace.py) requires exactly one integer per displayed denominator under nearest-tenth rounding with half ties up. These are exploratory unadjusted two-sided tests. With a four-comparison Bonferroni threshold of .0125 only depression placebo clears it. The outcome includes a wish to be dead, can include pre-existing symptoms and cannot establish new onset, attempts or deaths. Age was not randomised. Baseline differences, observation time and trial mix could explain the association. The anxiety comparison does not reproduce it.

A third question asks whether age modifies the treatment effect. The crude ratio of drug/placebo odds ratios in younger versus older adults is 0.76 (approximate 95% Wald interval 0.40–1.45) in depression and 1.47 (0.47–4.62) in anxiety. Both are imprecise. Interpreting the review as referring to effect modification makes it more defensible. A useful reanalysis would report trial-stratified age contrasts, baseline-negative transitions and the interaction separately. [Lean](VilTrace.lean) checks the crossed inequalities and a general counterexample, conditional on inputs. It says nothing about clinical causation.

## Two other changes along the citation chain

* The review gives 39–45% resolution on treatment. [Table 5](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4091/5540350/3d5099b0be55/yic-32-281-g007.jpg) gives 69/187 (36.9%) versus 54/164 (32.9%) in depression and 17/38 (44.7%) versus 7/24 (29.2%) in anxiety. The lower limit fails ordinary rounding. Both extremes of the larger contrast come from 62 anxiety participants. These are maximum recorded scores of zero during treatment among those with baseline ideation. No inference about durable resolution follows.
* [Mathews et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4314105/) reported C-SSRS ideation of 24.2% on placebo, 17.4% and 18.1% on vilazodone and 16.3% on citalopram. The [placebo comparison](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4091/5540350/19b66f9b0d1b/yic-32-281-g001.jpg) leaves out the active comparator by design. Ranking drugs by safety from that pool would exceed its scope. In the original trial one attempt appeared as a serious adverse event despite zero rated behaviours in that dose arm. Ascertainment matters.

This analysis uses Figure 1a independently of the [unresolved behaviour counts](VIL_SHIFT.md). No evidence here establishes intent or a change in clinical practice.
