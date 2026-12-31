# How many students had lower depression scores at both visits?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTUDENT_COURSE.md). Please use public evidence only.

The [source-table audit](SCORE_RANGE.md) found a striking standardised difference of 5.53 when we read the published SDs literally. Can the other statistics support that reading? In this [trial of religious rational emotive behaviour therapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC9575794/), they can. The summary statistics also require **at least 25 of 34 treated students** to have reported a drop of at least ten BDI-II points from baseline at both later assessments, under the assumptions below.

Ten points is an exploratory threshold for checking how widely the change was distributed. It does not define remission. Figure 1 reports 350 screened, 283 excluded and 67 randomised, with all 34 treated and 33 waitlisted students analysed. We assume complete paired observations, integer totals from 0 to 63, ordinary rounding, sample SDs and a conventional mixed-design repeated-measures ANOVA with pooled residual covariance and equally weighted group means for the time contrasts.

## Which statistic did the abstract report?

Table 2 gives six means and SDs. Each mean fixes an integer sum. The sum of squares must have the same parity as that sum. Table 3 gives standard errors for all three time contrasts. If w = 1/34 + 1/33, each squared SE is w/4 times the pooled variance of individual changes. This recovers narrow ranges for their sums of squares.

Of 768 candidate combinations of these aggregate moments, five reproduce all three F statistics and the Greenhouse–Geisser degrees of freedom. Three also reproduce the separate final-visit F. One numerical example follows.

| Statistic | Reconstructed | Published |
|---|---:|---:|
| Time F | 200.95315 | 200.953 |
| Group F across visits | 592.04340 | 592.043 |
| Group by time F | 294.76613 | 294.766 |
| Adjusted degrees of freedom | 1.25938, 81.85966 | 1.259, 81.860 |
| Final visit alone F | 786.3958 | 786.396 |

The abstract attaches 592.043 to the post-test result. That number matches the group effect averaged over baseline, post-test and follow-up. The ordinary post-test-only F ranges from 523.05 to 524.07 across all candidate margins. The statistical conclusion survives. The two tests ask different questions.

This agreement supports the table's SD interpretation. Matching moments does not verify the observations, establish that every candidate admits a participant-level dataset or independently replicate treatment efficacy.

## A bound on repeated improvement

Let X and Y be baseline score minus post-test and final score respectively. In the treatment arm their sums are 926 and 944. In controls they are −80 and −93. Across both arms, the sums of X², Y² and (X−Y)² are at most 28,936, 29,055 and 625. We allow all rounding-compatible Table 3 SEs, before filtering on the F tests.

Consider each treated student's contribution

    (X−33)² + (Y−33)² + 2(X−Y)².

If either drop is below ten, this costs at least 960. For instance, set u = X−33 and v = Y−33. Three times the expression is 5u² + (3v−2u)². If X ≤ 9 then u² ≥ 576. Interchange X and Y for the other case. The centre 33 is an algebraic choice to tighten the bound.

The control arm consumes at least 449 of the combined squared changes by expanding the nonnegative sums of (X+2)² and (Y+3)². That leaves a treatment budget no larger than 28,936 + 29,055 + 2×625 − 449 − 66×(926+944) + 68×33² = 9,424. Ten misses would cost at least 9,600. Thus at most nine treated students missed either threshold. At most ten controls could meet the final threshold, so at most ten could meet both.

The [Python enumeration](student_course.py) also checks thresholds of 1, 5, 15 and 20 points. [Lean](StudentCourse.lean) checks the count inequalities given the derived budgets. No individual records were used.

## What remains unknown

The paper describes a 12-week course and a waitlist. It calls the last assessment a two-week follow-up but also places it three months after post-test in Methods. The [registry mirror](https://trial.medpath.com/clinical-trial/e852dc1dc7d25caf/pactr202209591337370-intervention-depression-undergraduate-students) lists a September 2022 start, only 43 days before publication on 14 October. That interval cannot contain the full course. The original registry history was unavailable to this audit. The mirror may reflect an administrative date. We therefore report visits without assigning a duration of benefit.

The large self-reported difference survives these checks. The waitlist comparison cannot separate the specific intervention from attention, expectations or group contact. These tables do not measure whether academic functioning or everyday life improved.
