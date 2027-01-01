# What does symptom remission miss in STAR*D?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTARCOUNT.md). Please use public evidence only.

In the first citalopram treatment step, **260 of 812 symptom remitters** still fell below the study's quality-of-life benchmark. In the other direction, **at least 228 of 1,468 nonremitters** moved out of severe quality-of-life impairment. Both statements follow from [IsHak et al., quality of life, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4267902/). The authors themselves highlighted incomplete recovery. Here we bound transitions from their rounded margins and check whether a second report can supply the missing joint outcomes.

## What the first paper establishes by itself

The analysis uses complete records for 2,280 participants at level one. Remission means QIDS-SR ≤5. The study calls a Q-LES-Q score of at least 70.47 within normal limits and a score of 55.7 or lower severely impaired. These are survey thresholds derived from community norms. They do not define a good life for an individual.

| At exit | Within normal range | Intermediate | Severely impaired |
|---|---:|---:|---:|
| 812 remitters | 552 | 187 | 73 |
| 1,468 nonremitters | 111–112 | 278–280 | 1,077–1,078 |

Symptom remission is informative. Normal-range quality of life was about nine times as common among remitters. Yet using symptom remission as a yes/no prediction of normal-range quality of life gives **371–372 disagreements**, about 16.3% of these participants. This is disagreement between two labels, with neither treated as ground truth.

At entry, 644 eventual remitters were severely impaired. At exit 552 were in the normal range. At least 644 + 552 − 812 = **384** must belong to both groups. Among nonremitters at least 1,306 started severely impaired and at most 1,078 ended there. Thus at least 228 left that category, even if nobody newly entered it. Some could have moved only slightly across a cutoff. Neither estimate isolates a drug effect from natural history, care or selection.

## Can we link work and social functioning to quality of life?

[The functioning report, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4907070/) gives 654 of 812 remitters with Work and Social Adjustment Scale scores below 10 at exit. Its methods say QIDS-SR **below** 5. The quality-of-life report includes 5. Yet both report 812, 208, 30 and 8 remitters across the four levels.

If the 812 are the same people, between **394 and 552** met both benchmarks and at least **102** met the functioning benchmark without reaching normal-range quality of life. Those bounds are conditional. Matching totals cannot verify matching identities or distinguish wording from coding. The first paper's results above do not require this link.

## A follow-up discrepancy that can be narrowed down

Both papers give 414 participants at follow-up. Their Table 4 group sizes differ.

| Report | Printed remitters / nonremitters | What fits Tables 3 and 4? |
|---|---:|---|
| Quality of life | 193 / 221 | Only 194 / 220 |
| Functioning | 192 / 220 | No exact split under direct rounding. Only 194 / 220 with intermediate rounding to hundredths |

For quality of life, testing all 413 nonempty splits gives 123 → 114 normal-range remitters and 70 → 17 normal-range nonremitters, summing to the reported overall margins. Severe impairment counts are 28 → 26 and 90 → 150. These are reconstructed group counts at two times. For functioning, 54/220 gives 24.54545…%, which rounds directly to 24.5% or via 24.55% to the printed 24.6%. This is a possible reconciliation, not a verified correction.

A second check shows why the reconstruction remains provisional. With 123 → 114 in 194 people, no feasible paired table gives the printed McNemar p = .260 to three decimals under the exact two-sided, uncorrected or continuity-corrected tests. Coarser rounding could explain it. For 28 → 26, both exact and corrected tests can reproduce .860 with 17 leaving severe impairment and 15 entering it. A small net change can coexist with considerable movement in both directions.

[Enumeration and checks](starcount.py) use integer counts, common denominators within groups and ordinary half-up rounding. The script checks the archived quality-of-life XML and includes the functioning transcription. The optional cached-source check verifies that transcription against the published HTML tables. Participant identities and individual trajectories were unavailable.
