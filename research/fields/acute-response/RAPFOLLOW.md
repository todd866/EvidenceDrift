# What lasted after the school programme?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRAPFOLLOW.md). Please use public evidence only.

The [Mauritius trial](https://doi.org/10.1111/j.1475-3588.2010.00584.x) found a short-term depression difference that faded. Differences in coping and self-esteem persisted. The [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/) carried depression forward from this trial. Its follow-up plot also gives the trial ten more controls than it enrolled. Correcting that error barely changes the pooled depression estimate.

## The same students, three trajectories

[Methods, Attendance and Table 2](https://www.researchgate.net/publication/230020770_Preventing_Adolescent_Depression_in_Mauritius_A_Universal_School-Based_Program) describe individual allocation within grade and school, 80 per arm and complete assessments. These are unadjusted endpoint Hedges’ g values using the original scoring. The direction of benefit follows the investigators’ coding.

| Outcome | Immediately after | Six months | Favourable direction |
|---|---:|---:|---|
| Depressive symptoms (RADS-2) | −0.316 | −0.024 | Lower |
| Coping (YCI) | +0.322 | +0.268 | Higher |
| Self-esteem (RSE) | −0.673 | −0.454 | Lower |

The trial authors explicitly distinguished mental health promotion from prevention of clinical problems. Their baseline-adjusted analyses likewise report follow-up differences on coping and self-esteem. For coping, F(1,157) = 6.75 gives p ≈ .01027, just above the printed < .01 threshold and still below .05. The aggregate means cannot show whether the students who gained coping skills were the ones whose symptoms returned. The outcome trajectories alone cannot establish prevention of later illness.

## What the count error changes

[Analysis 4.6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/pdf/CD014722.pdf#page=470) uses 80 students per arm. Analysis 4.7 on the next page uses 80 and 90. All four follow-up means and SDs match the trial table. The three-study 1–6 month synthesis changes as follows when we replace only 90 with 80.

| Calculation | Total n | Mauritius weight | Pooled g (95% CI) |
|---|---:|---:|---:|
| Printed inputs | 385 | 44.31% | −0.0026 (−0.2031, +0.1979) |
| Allocation restored | 375 | 42.90% | −0.0021 (−0.2051, +0.2009) |

The broader pool adds two studies at follow-up. Only the Mauritius rows above track the same sample across time. The [replay](rapfollow.py) checks the PDF and uses the RevMan Hedges’ g variance and inverse-variance weights. Q is below two in both pools, so DerSimonian–Laird estimates zero between-study variance.

## A separate unresolved question in Tanzania

[Berger et al.](https://pubmed.ncbi.nlm.nih.gov/30091688/) assessed 183 pupils after treatment and again at eight months. Review plots 4.8 and 4.10 both show 13.78 versus 16.05 on the anxiety scale, with different SDs. Plot 4.9 concerns another trial. The identical means need checking against the primary table, which we could not verify. They are insufficient evidence of duplicated data.

The review describes six classes and a cluster design. The displayed inputs reproduce both intervals with a simple independent-pupil calculation. As a sensitivity check, assume six equal class clusters, a common intraclass correlation and a t reference with four degrees of freedom. With correlation .05, the immediate interval is −4.18 to −0.36 points. With .10 it is −4.68 to +0.14. At eight months those intervals are −4.11 to −0.43 and −4.60 to +0.06. This illustration assumes no prior adjustment in the inputs. It cannot replace the actual assignment structure or class-level analysis. See [the six-table audit](SOFTRACE.md) for the distinct reporting discrepancies.
