# How many patients changed their account when the group looked stable?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FADMISSION_FLOWS.md). Please use public evidence only.

[Gardner et al. (1999), Table 5, p. 1389](https://psychiatryonline.org/doi/pdf/10.1176/ajp.156.9.1385#page=5) report paired comparisons after discharge. Their [abstract](https://pubmed.ncbi.nlm.nih.gov/10484949/) describes stable perceptions of coercion. The [2025 scoping review](https://doi.org/10.3390/healthcare13151868) cites this as reference 43 among studies finding no significant change. That narrower description holds. Neither a paired mean test nor a test of equal marginal proportions establishes that the same people gave the same answers.

## Recovering both directions

[Python](admission_flows.py) enumerates all integer transition tables matching the reported margins and McNemar statistic rounded to two decimal places. The footnote names the test but leaves the correction unspecified. With continuity correction every binary row has a solution using the counts. Without it four of six have none. The estimates below assume the corrected test throughout. These are reconstructions, not recovered participant records.

| Report | Pairs | Yes at admission → after discharge | No → yes | Yes → no | Total switched |
|---|---:|---:|---:|---:|---:|
| Positive pressures |270|117 → 108|29|38|67|
| Negative pressures |270|72 → 73|1–73|0–72|1–145|
| Angry |251 by cells|71 → 72|1–72|0–71|1–143|
| Sad |257|155 → 153|20–32|22–34|42–66|
| Relieved |252|179 → 187|28|20|48|
| Frightened |258|112 → 119|44|37|81|

The angry row labels 252 but the two sets of cells each sum to 251. The frightened row alone also allows 111 changes without correction. The pressure questions distinguish persuasion and inducement from threats and force. These rows concern reports about admission, not measures of the coercion score itself. Changed reports can reflect recall, reinterpretation, question framing or measurement error.

For positive pressure the corrected statistic is (9−1)² divided by the number switching. Only 67 yields 0.96 after rounding. In [Table 3](https://psychiatryonline.org/doi/pdf/10.1176/ajp.156.9.1385#page=4), 42 of 261 changed their view of whether hospitalisation was needed, 33 in favour and nine against. Even if all 42 and all nine without paired need judgements were among the 67, at least 16 changed their pressure report while retaining their judgement of need. [Lean](AdmissionFlows.lean) checks both integer claims, assuming the tables draw from the same 270 follow-ups. The report gives 433 initial interviews. No extrapolation to those lost to follow-up is warranted.

## Movement on the actual coercion scale

This was a weighted 0–5 score. Table 5 gives 1.31 → 1.42 with paired t = 1.42 on 269 df. Let d be the within-person change, m its mean, n = 270 and Q the sum of squared changes. The ordinary paired t identity gives

    Q = n m² [1 + (n−1)/t²].

Even using m = .10 and |t| = 1.425, favourable rounding limits, Q exceeds 360.37. The root mean square change therefore exceeds 1.15 points. Since |d| ≤ 5, Q ≤ 5 Σ|d|. Combining this with 27 ≤ Σd ≤ 32.4 forces at least ten increases and four decreases. At least four people moved by more than one point because k such movements allow Q ≤ 270 + 24k. These are conservative bounds under the stated range and usual paired t, with no assumption of integer scores. They do not identify clinical importance or cause.

## Which results reached the reviews?

The [2012 meta-regression](https://doi.org/10.1192/pb.bp.111.037358) took its 22% for 171 Lidz cases from personal correspondence. The disputed [1998 model coefficients](LIDZ_MODEL.md) are separate inputs from that prevalence. Its six-study direct legal-status comparison cites references 21 and 27–31, excluding Lidz (24). No arithmetic propagation of the regression issue into that comparison was found. The review's between-study timing comparison (OR 1.9, 95% CI 0.8–4.4) cannot rule out individual revision of accounts. The 1999 follow-up provides a way to see how much movement group summaries can hide. It does not identify reporting bias or establish which report was more accurate.

[All eight citations behind the trajectory passage](TRAJECTORY.md)
