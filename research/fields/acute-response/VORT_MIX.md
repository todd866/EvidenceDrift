# Can the same trial results point in opposite directions in two clinics?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVORT_MIX.md). Please use public evidence only.

The [vortioxetine pooled analysis](https://doi.org/10.1017/S109285291900097X) reports a lower crude proportion with any recorded suicidal ideation or behaviour during treatment on drug than placebo (15.4% versus 17%). The baseline split matters.

## One repair and one separate scientific question

The discussion places two transitions to behaviour among 1,638 participants and describes their starting state as ideation or behaviour. [Table 6](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S109285291900097X:S109285291900097X_tab6.png) places both in the group starting with **neither**. One other person among 280 starting with ideation moved to behaviour. All three fit [Table 4](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S109285291900097X:S109285291900097X_tab4.png). Correcting the origin changes the history of the events while leaving the total intact. A missing word could explain it.

Take the highest recorded postbaseline Columbia scale category. Count any positive category, including passive wishes. Exclude those starting in the behaviour category. The first row measures emergence since baseline, which can include recurrence. The second measures at least one subsequent positive assessment, which need not mean continuous symptoms.

| Starting state | Drug | Placebo | Difference in percentage points |
|---|---:|---:|---:|
| Neither | 111/1,638 | 99/1,019 | −2.94 |
| Ideation | 184/280 | 104/176 | +6.62 |

The difference between those contrasts is 9.56 points. A crude four-cell Wald interval is 0.16 to 18.97 points under independent binomial sampling. Pooling ignores trial mix, varying follow-up and multiple exploratory comparisons. This is a lead for trial-stratified reanalysis. It cannot establish a causal subgroup effect. The [earlier safety analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4794082/) used a stricter lifetime-negative starting state for its 39/1,464 and 34/836 ideation comparison. Those counts answer a different question.

## Change only the population weights

Give both arms the same hypothetical fraction p starting with ideation. Multiply the first difference by 1 − p and the second by p, then add. These are sensitivity scenarios, without evidence that any particular clinic has these rates. The same calculation applied to two other depression pools yields a counterexample to any universal reversal.

| Pool | 15% starting with ideation | 50% | Fraction at sign change |
|---|---:|---:|---:|
| Vortioxetine | −1.51 pp | +1.84 pp | 30.73% |
| [Levomilnacipran](LEV_SHIFT.md) | +1.42 pp | −0.67 pp | 38.85% |
| [Vilazodone](VIL_SHIFT.md) | −1.88 pp | −2.74 pp | None |

These are within-pool contrasts with placebo. Different trials and scoring rules preclude ranking the drugs. In [Table 1](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S109285291900097X:S109285291900097X_tab1.png), seven of ten trials used the scale and the doses differ by trial. The 10 mg arm alone shows no reversal against the pooled placebo comparator. It lacks a matched comparison here.

**The 50% example is fragile.** Relative to Table 4 baseline counts, Table 6 lacks paired classifications for 15 and 5 treated participants and 21 and 3 placebo participants in the two strata. Assuming nesting, assign all missing outcomes in each arm first favourably and then unfavourably. The crossing moves between 18.76% and 50.20%. The 15% contrast stays negative (−3.38 to −0.38 points). At 50% it spans −0.019 to +3.16. Opposite endpoint signs survive every such completion. These are missing-data bounds, without sampling uncertainty.

[Calculation](vort_mix.py) · [Lean check of every whole-percent mix using the paired counts](VortMix.lean)

## How would a patient record audit handle this?

Synthetic exercise. At intake a person reports no current thoughts and a prior episode last year. A later assessment is positive. The record has no adverse-event code. An auditor calling this a first lifetime episode or treating the blank code as a negative assessment would make two avoidable mistakes.

Freeze the timeline at each decision. Separate what was documented, what was available to the team then, what the patient recalls and what remains unknown. Ask which source definition fits and what action the contemporary plan required. Check who received the result, who accepted responsibility and what follow-up can be verified. Missing documentation warrants a question. It cannot establish that nobody acted.

Give reviewers identical histories with the later outcome hidden. Then randomly reveal different synthetic outcomes and measure changes in their ratings of the earlier decision. A shift without new information about that decision is a warning about the audit process. Assess the subsequent response separately. Keep records local and return dated questions with source passages for human review. No patient records belong in this public project.
