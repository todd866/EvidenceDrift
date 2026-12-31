# Did work change depression symptoms beyond what cash bought?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCASH.md). Please use public evidence only.

[Hussam, Kelley, Lane and Zahra](https://doi.org/10.1257/aer.20211616) randomised offers in Rohingya refugee camps in Bangladesh. The 745 participants faced highly constrained employment options. The work involved recording activities in the neighbourhood. The cash comparison paid approximately the same amount. Use the direct work–cash tests, since comparing two separate tests against the smaller-payment control could give the wrong inference.

[Our script](cash.py) reads the [article](https://www.hbs.edu/ris/Publication%20Files/Hussam_Reshmaan_J01_The%20Psychosocial%20Value%20of%20Employment_efe9e3c2-98a1-435b-8ab4-ce0f42f2416b.pdf) and [supplement](https://assets.aeaweb.org/asset-server/files/17595.pdf) directly. It subtracts printed coefficients and reads the authors' sharpened q-values for the contrasts. These are aggregate checks. We located the [replication deposit](https://doi.org/10.3886/E174781V1) but did not obtain the underlying files or refit the regressions.

## While the work was available

Tables 2 and 6, 726 observations. Positive differences favour work. The purpose questions measure perceived relative value to others. They do not establish objective social influence or belonging.

| Selected measure | Work minus cash in SD | Reported q |
|---|---:|---:|
| Fewer symptoms on adapted PHQ | 0.226 | .019 |
| Self-worth | 0.227 | .013 |
| Locus of control | 0.193 | .033 |
| Life satisfaction | 0.064 | .103 |
| Sociability | 0.088 | .103 |
| Perceived value to family | 0.175 | .019 |
| Perceived value to community | 0.158 | .073 |

Table A2 asks about days in the past week. All nine item estimates favour work, ranging from 0.17 to 0.41 fewer days per symptom. Six of nine work–cash comparisons have q below .05. The largest difference concerns feeling bad about oneself or of little worth. Symptoms overlap within days. The numbers should not be summed into days free of depression.

[Lean](Real.lean) verifies a bound for reweighting the printed contrasts. Even subtracting 0.01 for independent nearest-hundredth rounding of two coefficients, any nonnegative integer weights with positive total yield an average reduction of at least 0.16 symptom-days. Rational weights follow by clearing denominators. This is a property of the point estimates, with no allowance for sampling uncertainty. Component-specific adjustments mean that re-estimating a newly constructed index need not return that average.

## Six weeks after work ended

Table A4 uses five components for the later psychosocial index versus seven in Table 2. Both include stress, life satisfaction, locus of control and sociability. The later index adds a two-question well-being measure and omits the PHQ, self-worth and stability. The authors disclose this. The contrast of +0.120 SD (p=.048) cannot be divided by the earlier +0.155 to estimate retention of the same effect.

Of the four shared measures, only reduced stress clears q=.05 for work versus cash at follow-up (+0.237 SD, q=.038). Locus of control is +0.094 (q=.343). Neither comparing significance across waves nor comparing point estimates without covariance tests decay. Persistence of a depression-specific effect is unresolved by this follow-up.

Table A7 offers workers either advance schedule information or weekly notification. Both have a job. The intervention varies predictability and leaves the presence of routine bundled with work. A direct test of agency would vary decision rights over otherwise similar tasks, measure whether choices change outcomes, and repeat the same symptom and functional assessments after the role ends. Nothing here estimates what fraction of depression in another setting is adaptive.
