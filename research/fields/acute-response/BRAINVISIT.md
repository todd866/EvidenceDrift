# How many patients lived long enough to show a response?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBRAINVISIT.md). Please use public evidence only.

In a [randomised trial of simvastatin with whole-brain radiotherapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7838650/), the response advantage among patients who underwent MRI was **18.6 percentage points**. Count everyone assigned and ask who was alive with a response at the planned assessment. **Even the most favourable assignment of missing outcomes gives only 16 points.** The least favourable gives −4. These are bounds on the observed cohort, not confidence limits on treatment efficacy.

## From assignment to MRI

The planned scan was four weeks after radiotherapy. Figure 1 and the Results distinguish attendance from imaging. One patient attended but was too unwell for MRI.

| Patient pathway | Simvastatin plus radiation | Radiation alone |
|---|---:|---:|
| Randomised | 25 | 25 |
| Died before completing radiotherapy | 4 | 5 |
| Further deaths by assessment | 5 | 2 |
| Missed follow-up across both intervals | 1 | 3 |
| Reached assessment | 15 | 15 |
| Underwent MRI | 14 | 15 |
| Responded on MRI | 11 | 9 |

The identical attendance totals hide different paths. Death prevents being alive with a response at this visit. Missing imaging leaves that status unresolved. The trial assessed tumour response. Being alive with a radiological response is our alternative endpoint. Neither endpoint establishes symptom relief or quality of life.

* Among scanned patients, 11/14 versus 9/15 gives +18.57 points. The two-sided Fisher test reproduces Table 2 (p = 0.427).
* Across everyone assigned, a **documented** response gives 11/25 versus 9/25, or +8 points (exploratory Fisher p = 0.773). This counts absence of documentation as failure to document.
* For **actual** response while alive, let x and y count additional responders among those without scans and without recorded early deaths. Then x ranges from 0 to 2 and y from 0 to 3. The contrast in percentage points is 4 × (2 + x − y). The exact possibilities are −4, 0, 4, 8, 12 and 16. No missing-at-random assumption is needed.

[Lean 4.37.1](BrainVisit.lean) proves both directions of this set equality and the strict comparison with the scan-only contrast. It assumes the transcribed paths, one scheduled assessment, and unrestricted binary outcomes for the five unresolved patients. The [Python check](brainvisit.py) verifies the source tables and independently enumerates the possibilities. Figure 1 counts were transcribed manually. The sign can change across compatible completions. This does not establish a causal reversal.

## Which numbers reached later evidence summaries?

| Source | What it records |
|---|---|
| [Thomas et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7661422/) | 50 in the trial characteristics and response percentages of 78.6% and 60%, corresponding to the scanned subset. |
| [ASCO–SNO–ASTRO, recommendation 3.6](https://doi.org/10.1200/JCO.21.02314) | Cites the primary trial directly as one of three sensitiser trials, each testing a different agent. The panel strongly recommends against offering radiation sensitisers for brain metastases and rates the evidence low quality. |
| [Shokr et al. (2025), Tables 2 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570484/) | Lists 30 participants, 15 per arm, and repeats 15 versus 15 alongside both overall and progression-free survival medians. These counts match attendance exactly. They match neither allocation nor MRI availability. |

The trial starts its survival clocks at treatment initiation. We found no analysis restricted to the 30 later attendees that would explain those median rows. Nor can we establish how the reviewers chose 30. The 2025 authors flag the trial as high risk of bias and report the medians descriptively. We found no basis to assign a change in pooled weight to that discrepancy.

The guideline predates the 2025 review. It does not rely on that review's denominator. The trial itself reported no significant response difference. This audit gives no reason to reverse the recommendation and cannot establish how a panel would vote without the study.

For a separate question about how the survival estimates were reconstructed in an earlier review, see [the curve audit](KMROUTE.md).
