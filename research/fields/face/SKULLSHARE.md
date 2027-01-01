# How much can limb bone tell us about the skull?

> **Working analysis · open for review.** AI-assisted reanalysis of published correlations and marker summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Skull%20and%20limb%20overlap). Joint uncertainty estimates would improve the comparison.

A coastal community might recruit strong swimmers, pass skills through families and change the amount of heavy work children do on land. Would a shift toward lighter limbs carry the skull along with it? **There is a shared genetic component to bone mineral density across these regions. Much of the variation in the skull remains outside what the limbs capture.** External brow projection is a further step away.

The [two swimmer cohorts](SWIMCHANGE.md) left the head out of their body measures. A [study of regional bone density](https://pmc.ncbi.nlm.nih.gov/articles/PMC4063697/) did measure the skull, arms and legs on the same scans. Its correlation analysis used about 4,890 children in the Avon birth cohort at around age nine. Its separate genetic association analysis combined Avon with Generation R. Neither analysis compared swimming histories.

## How closely do the regions move together?

Table 1 estimates correlations between the genetic contributions tagged by common variants, between the remaining components and between the adjusted measurements themselves. I used the table's 0.44 for the skull–leg genetic correlation. The abstract gives 0.43. The main adjustment uses height for skull and weight for limbs, along with age and sex. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC4063697.1/pgen.1004423.s016.docx) adjusts for both size measures throughout.

| Component | Skull–leg | Skull–arm | Arm–leg | Skull variance captured using both limbs |
|---|---:|---:|---:|---:|
| Adjusted measurements | 0.31 | 0.40 | 0.64 | 16.49% |
| Common genetic component | 0.44 | 0.58 | 0.78 | 33.68% |
| Common genetic component, both size measures | 0.46 | 0.58 | 0.80 | 33.64% |
| Residual component | 0.20 | 0.24 | 0.55 | 6.42% |

Each percentage refers to variance **within that row's component**. For standardised skull, leg and arm values let x, y and z denote the three correlations in table order. The best linear combination of the limb values gives R² = y² + (x − yz)²/(1 − z²). This reconstructs the implications of the rounded pairwise estimates. It has no independent prediction sample. The residual can include measurement error and genetic effects missed by the model.

At the main genetic estimates, arms alone give 33.64%. Adding legs contributes just 0.039 percentage points because 0.44 is close to 0.58 × 0.78. **That tiny increment is uncertain.** Moving each of the three genetic correlations independently by zero or one reported standard error in either direction gives 27 scenarios. Joint R² ranges from 24.0% to 63.0% and the largest increment reaches 18.2 percentage points. The errors need not move independently. These ranges are a sensitivity check.

The broader ordering has more support. The arm–leg genetic correlation exceeds skull–leg by 0.34. Even adding the two standard errors gives at most 0.166 for the standard error of the difference, whatever their covariance. A normal approximation places the lower endpoint at 0.015 using that bound, or 0.032 under the second adjustment. These are exploratory, uncorrected contrasts using printed numbers. Similar results under two adjustments reuse the same children.

## Which markers travel together?

I checked all 66 previously associated markers in [Table S8](https://pmc-oa-opendata.s3.amazonaws.com/PMC4063697.1/pgen.1004423.s024.docx). Four lack regional estimates. The 62 available rows reproduce the article's counts at both cutoffs. I count marker rows because several can map to the same region.

| Cutoff | Body excluding head | Legs | Arms | Skull | Skull and at least one limb | Skull alone among all four |
|---|---:|---:|---:|---:|---:|---:|
| p < 0.05 | 31 | 28 | 26 | 26 | 21 | 4 |
| p < 0.00019 | 9 | 7 | 6 | 10 | 3 | 6 |

The exact cutoff 0.05/(66 × 4) gives the same second row. At the looser threshold 14 skull hits also appear in both limbs. At the stricter threshold only one does. Crossing a threshold at one site and missing it elsewhere cannot by itself establish a site difference.

One narrow exception matters for auditing. The paper describes universal agreement in direction for nominal associations. Using earlier estimates with p < 0.05 to set the reference sign, **110 of 111** regional hits agree. The T allele at rs9533090 has earlier spine and femoral neck estimates of −0.10 and −0.05 standard deviations, against +0.04 for skull (p = 0.00585). A [second publication, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4138988/) also lists T with negative spine and neck estimates. It reuses earlier evidence and supplies no independent skull replication. The exception disappears under the stricter cutoff. A coding discrepancy, chance and a genuine difference remain possibilities.

Table 3 of the regional study illustrates why marker names alone tell us little about shape. The A allele at rs2908004 near WNT16 has positive estimates at all three sites, largest in arms. The C allele at rs754388 in RIN3 has an estimated +0.130 SD in legs and +0.035 SD in skull. Neither finding identifies a brow-ridge variant.

## What this changes in the coastal reconstruction

I would allow a shared inherited influence on skeletal mineralisation alongside local changes in loading and growth. A shift in the mix of inherited traits among specialist families could extend beyond the bones doing the work. The observed association is also compatible with substantial local variation. We cannot use the 33.68% as a multiplier for how much skull mass would disappear under selection on swimming. That calculation would require information about fitness, genetic variances and the covariance of the actual traits under selection.

The missing link to [frontal support](WALLBUDGET.md) is particularly specific. Areal mineral density averages across projected bone. A [sinus wall](SINUSWALL.md) can vary in thickness and support while an external outline stays fixed. Paired regional density measurements supply one part of that history. They leave the contact geometry, occupational exposure and any ancient selection pressure unresolved.

Run `sh replay_skullshare.sh` here with Python 3.9+, curl and Lean 4.36.0. The [replay](replay_skullshare.sh) checks four source digests, runs the [analysis](skullshare.py), compares [output](skullshare.txt), runs [tests](test_skullshare.py) and checks [Lean](SkullShare.lean). Lean verifies arithmetic bounds and the printed sign exception. The marker check respects S8's starred comparator columns for volumetric measurements. All inputs are published summaries.
