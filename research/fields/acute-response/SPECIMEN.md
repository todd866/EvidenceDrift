# Which tests belong in the urine rankings?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSPECIMEN.md). Please use public evidence only.

Five of the 20 individual markers and one of the 15 panels in the [bladder cancer review’s Tables 3 and 4](https://doi.org/10.3389/fonc.2025.1649420) trace exclusively by exact name in Table 1 to [Yu’s serum study](https://doi.org/10.1080/07853890.2023.2172206). The [denominator audit](FRAME52.md) identified the extraction problem. Here it reaches published comparative results.

| Urine table | Entries supported only by Yu in Table 1 | Printed row positions |
|---|---|---|
| Individual | miR-381-3p, miR-142-5p, miR-451a, miR-223-3p, miR-27b-3p | 9, 11, 12, 16, 17 |
| Combined | miR-27b-3p/miR-381-3p/miR-451a | 11 |

**Neither leader changes if the six entries are deleted with scores held fixed.** In each table every deleted entry has a retained alternative with both higher printed sensitivity and higher printed specificity. Consequently none could win under any strictly increasing function of those two point estimates. This does not establish superiority under sampling uncertainty. The printed order includes ties.

A refit could change the scores themselves. The linked supplement describes the search strategy. We have no fitted model inputs or posterior draws to verify a corrected superiority index. We also cannot identify which rows contributed to the broad microRNA category in Figure 3.

## A second source exposes a blind spot in arithmetic checks

[Singh et al.](https://doi.org/10.1007/s11010-022-04431-2) collected serum from 25 cancer patients and urine from 15. Their [Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9021364.1/11010_2022_4431_Fig5_HTML.jpg) compares those urine samples separately against 15 healthy controls and 10 patients with benign prostatic hyperplasia (BPH). The review reproduces all six AUCs, sensitivities and specificities. Its urine rows use 25 cases every time and 35 or 10 controls. **All six pass the internal group-size check because the cells agree with the wrong denominators.**

| Urine miR-203 | True positives | True negatives |
|---|---:|---:|
| Healthy comparison, source-implied | 14/15 | 12/15 |
| Healthy comparison, review | 23/25 | 28/35 |
| BPH comparison, source-implied | 14/15 | 9/10 |
| BPH comparison, review | 23/25 | 9/10 |

The three exact marker names (miR-9, miR-34a and miR-203) appear in Table 6 for blood, absent from Table 3 for urine. Singh also measured serum, so this does not show that urine data entered the blood model. An explicit inclusion ledger would explain the omission.

## What would perfect extraction still miss?

Assume the same 15 cases and 15 healthy controls had both urine tests at the thresholds in Singh Figure 5A and 5E. The marginal results imply that miR-9 detected all 15 cases and miR-203 detected 14. They falsely flagged four and three controls respectively. The figures do not identify how those errors overlap.

| Rule | Cases detected | Healthy controls flagged |
|---|---:|---:|
| Require both positive | 14 | 0–3 |
| Accept either positive | 15 | 4–7 |

All four possible overlaps are attainable with these margins. Requiring both could eliminate every false positive from miR-203 or eliminate none. The additional information needed is the joint classification by disease group at fixed thresholds. These are finite-sample bounds under the stated pairing assumption. They exclude sampling uncertainty, threshold selection and transfer to a new population.

[Replay](specimen.py) checks the review and Singh XML, pins the manually transcribed figure, checks the two published lists and enumerates compatible joint tables.
