# What does a relapse after stopping an antidepressant mean?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FSSRI.md). Please use public evidence only.

In ANTLER, people assigned to discontinue antidepressants had more withdrawal symptoms and more episodes meeting the trial's definition of depression relapse. Those are two consequential observations. The published counts do not establish how often the same symptoms contributed to both. We also found a numerical discrepancy in the study validating the relapse interview. Its other six agreement estimates checked out.

This targeted audit followed questions about the experience of stopping SSRIs. The [four-drug coverage analysis](COVERAGE.md) did not sample the SSRI class. We chose ANTLER for its randomised comparison and public measurement data, then checked evidence that could support or challenge the interpretation. This is not a systematic review of all antidepressants.

## Three decisions that need different evidence

**Starting.** One [SSRI review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5299662/) reported an average advantage of 1.94 Hamilton depression scale points over placebo (95% interval 1.37–2.50 across 49 trials reporting this outcome). A small mean difference does not reveal how many individuals would have experienced little additional benefit. That requires more than two marginal means. In the [PANDA primary care trial](https://pubmed.ncbi.nlm.nih.gov/31543474/), six-week depression scores gave an adjusted sertraline-to-placebo ratio of 0.95 (0.85–1.07). Anxiety and self-reported mental health improved. A decision based entirely on the primary depression score would miss those outcomes.

**Continuing.** ANTLER enrolled primary care patients already on long-term antidepressants who felt well enough to consider stopping. The [NIHR report, pages 21–26](https://njl-admin.nihr.ac.uk/document/download/2038166#page=49) records relapse in 135/240 assigned to discontinue and 92/238 assigned to continue over 52 weeks. We calculate an excess of **17.6 percentage points** (approximate 95% Newcombe interval 8.7–26.1). This crude risk comparison differs from the trial's primary time-to-event analysis, HR 2.06 (1.56–2.70), which omitted ten people without event timing. We did not substitute the later medication-status counts of 134 and 89. Assignment included the possibility of restarting. This population does not represent everyone deciding whether to start.

**How to stop.** In ANTLER the transition to placebo took one month for fluoxetine and two months for the other drugs. A [network meta-analysis of stopping strategies](https://pubmed.ncbi.nlm.nih.gov/41386898/) reported relapse risk ratios against abrupt discontinuation of 0.52 (0.38–0.72) for slow tapering with psychological support and 0.51 (0.46–0.58) for standard-dose continuation. Similar estimates against a common comparator do not establish equivalence for every patient or drug. An AI offering only “continue or stop” omits a choice that may affect the result.

## Can the interview reproduce its own classification?

The [NIHR report, Tables 4–5](https://njl-admin.nihr.ac.uk/document/download/2038166#page=46) and [PLOS ONE reliability study, Tables 2–3](https://doi.org/10.1371/journal.pone.0280997.t003) report κ = 0.84 (0.71–0.97) for binary relapse. These reports share the same data. The interviews were about 30 minutes apart.

| First interview | Second negative | Second positive | Total |
|---|---:|---:|---:|
| Negative | 301 | 15 | 316 |
| Positive | 18 | 62 | 80 |
| Total | 319 | 77 | 396 |

Observed agreement was 363/396, or 91.7%. Chance agreement from the margins is (316 × 319 + 80 × 77) / 396². Subtracting this from observed agreement and dividing by one minus chance agreement gives **κ = 76/103 ≈ 0.738**. Binary quadratic weighting assigns the same distance to both off-diagonal cells and gives the same answer. Holding the margins fixed, no integer overlap produces a kappa rounding to 0.84. The two age groups add back to the printed cells exactly.

| Other Table 3 rows | Published | Recalculated |
|---|---:|---:|
| ICD-10 | 0.74 | 0.743 |
| Age 18–56 | 0.78 | 0.778 |
| Age 57–74 | 0.70 | 0.697 |
| Degree or higher | 0.79 | 0.791 |
| A level or equivalent | 0.74 | 0.739 |
| GCSE or lower | 0.66 | 0.657 |

The [article](https://doi.org/10.1371/journal.pone.0280997) separately gives the same 0.84 and interval for agreement on **month** of relapse. A copied statistic is a possible explanation. We cannot identify the source of the discrepancy. We checked point estimates, not the original interval code. A repeatable interview can consistently classify withdrawal-associated distress as depression. Equally, a patient can experience both. Lowering the reliability estimate does not identify either mechanism or change the trial counts.

[Table 4](https://doi.org/10.1371/journal.pone.0280997.t004) offers another check. Of 99 people meeting the relapse definition, 62 felt worse (62.6%). Of 142 feeling worse, 62 met the definition (43.7%). The results use the first denominator. The discussion's wording about identifying two thirds among those feeling worse invites the reverse reading. Our reconstructed odds ratio 5.55 (3.44–8.95) agrees with the paper. Neither question establishes why someone felt worse.

## How much would reclassification change the conclusion?

The [interview definition, report page 15](https://njl-admin.nihr.ac.uk/document/download/2038166#page=43) required low mood or loss of interest lasting at least two weeks and a symptom threshold across five sections including sleep, concentration and fatigue. Brief physical symptoms alone would not suffice. The modified withdrawal checklist separately measured new or worsening symptoms. The estimated excess symptom counts were 0.51 at six weeks, 1.87 at twelve (95% interval 1.46–2.28), 0.50 at 26, 0.94 at 39 and 0.32 at 52 (−0.02 to 0.65). These are group differences. They cannot tell us how many people had severe symptoms continuously, and some resumed treatment.

For a hypothetical narrower outcome remove D recorded relapses in the discontinuation group and M in maintenance, retaining everyone in their assigned denominator. Count a person as removed only if no qualifying episode remains over the year. The risk difference becomes (135 − D)/240 − (92 − M)/238.

* With M = 0, D = 21 is the first count at which a recalculated approximate 95% interval includes zero. The point difference remains +8.8 points. These intervals treat relabelling as fixed.
* With M = 0, D = 43 is the first count at which the observed excess disappears. That is 31.9% of the 135 recorded relapses. Removing five maintenance events raises the threshold to 48. These are sensitivities, not estimates of misclassification.
* The [baseline table](https://njl-admin.nihr.ac.uk/document/download/2038166#page=51) includes 461 people on sertraline, citalopram or fluoxetine and 17 on mirtazapine. Across all 90 ways of allocating relapse counts to the latter group consistent with arm totals alone, the SSRI-only observed excess lies between 14.6 and 21.9 points. The corresponding one-arm reversal threshold ranges from 34 to 51. These are arithmetic bounds, not sampling intervals. They rule out the small non-SSRI group as the sole source of the observed difference.

**Post hoc check against an actual alternative definition.** A [later analysis, Table 1](https://doi.org/10.1017/S0033291723002659) used ICD-10 criteria and described 204 relapses among 477 participants. If every case under this definition was also an original case, at most 92 could be in maintenance. Even assigning the one excluded participant to minimise the difference, the observed excess would be at least 112/240 − 92/237 = 7.85 points. Without nesting, reversing the direction would require at least 102 maintenance cases, hence at least ten previously negative maintenance participants changing to positive. These conditional statements do not demonstrate nesting or recover the secondary arm counts. A stricter symptom rule still cannot adjudicate mechanism.

## Withdrawal as an outcome in its own right

A [double-blind interruption experiment](https://pubmed.ncbi.nlm.nih.gov/10827885/) compared continued treatment and five days of placebo substitution within patients. Interruption of paroxetine impaired functioning by day five. Findings were less pronounced for sertraline and no significant increase was found for fluoxetine within that short window. This experiment can establish short-term disruption while missing delayed symptoms.

A [2024 synthesis across antidepressants](https://pubmed.ncbi.nlm.nih.gov/38851198/) estimated severe discontinuation symptoms in 2.8% (1.4–5.7%) after antidepressants and 0.6% (0.2–1.3%) after placebo. These separate pooled estimates cannot quantify the risk for a particular long-term SSRI user. [NICE guidance](https://www.nice.org.uk/guidance/ng222/chapter/Recommendations) recognises severe symptoms and occasional persistence for months. Whether or not a symptom meets a depression definition, its intensity, duration, functional impact and the effort of stopping matter when considering treatment.

For a decision system, store the baseline indication, exposure duration, drug, taper schedule, support offered, symptom timing, daily function, restart and later recurrence separately. A 52-week binary label loses the sequence. The missing evidence for attribution is a comparison of these trajectories under alternative stopping strategies with independent assessment of depression and withdrawal.

## Audit trail

[Plan](SSRI_PLAN.md) · [Arithmetic and XML checks](antler.py) · Output · [Tests](test_antler.py) · [Lean bounds](Antler.lean) · Lean 4.36.0 verification

We inspected the NIHR PDF and extracted the [PLOS XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10019660/fullTextXML) independently. The code checks both file hashes. A [fresh Gemini review](antler_reader.py) received the tables and methods passages without our analysis and reproduced the 0.738 result, six corroborations and the two conditional proportions. The reviewer misnumbered the tables in its answer. Table labels above follow the originals. Prompt SHA-256 was a163df28a5ac3fe0eb32cfe0668c1c951aabd6ea57045d0b5b30db38fee8b14b. Two AI readings do not supply independent patient-level adjudication.
