# Which patients did the review count?

Four people in one placebo group had 27 serious adverse events between them. In a risk calculation, a review used all 38 events in that group as if 38 different people had been affected. The trial reports 12. That distinction changes the pooled result across eleven trials.

These three checks compare safety data in published reviews and a research dataset with the source trials. Two AI systems reviewed the evidence separately, without seeing each other's answers. No human has verified these checks. We selected these cases for investigation, so their frequency here says nothing about how often this happens.

## Twelve people had 38 serious events

The [BACC Bay trial, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7646626/#t4) distinguishes serious events from the people who had them. The [appendix, Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC7646626.1/NEJMoa2028836_appendix.pdf#page=11) shows why it matters. Four placebo recipients had six, six, six and nine events. The trial kept one additional placebo recipient in its safety analysis, giving 82 in that arm.

| What was counted | Tocilizumab | Placebo |
|---|---:|---:|
| Serious events | 36 | 38 |
| People with at least one serious event | 28 | 12 |
| People in the safety analysis | 161 | 82 |

[Figure 4 of the review](https://pmc-oa-opendata.s3.amazonaws.com/PMC9037226.1/TEMI_A_2059405_F0004_PB.jpg) uses 36/161 and 38/82 in a binary risk calculation. The row gives a risk ratio of **0.48**. Counting each affected person once gives **1.19**. Other rows in the same plot use people. For example, [Table 3 of the TOCI-2 trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8819469/#TB3) gives 31 and 27 affected people, matching the plot, and 93 and 55 events. Total event burden is a useful outcome in its own right. It cannot tell us how many people experienced an event.

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9037226/#T0002) rates the tocilizumab comparison high certainty. Replacing just this row and refitting the random-effects analysis moves the pooled risk ratio from **0.83 (95% CI 0.71–0.97)** to **0.91 (0.80–1.03)**. The estimate still favours treatment, but the interval now includes equal risks. This check concerns one secondary safety outcome. It leaves the mortality analysis untouched.

## A placebo count of 29 where the trial reports 67

In [EMPACTA, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7781101/#t3), 127/250 people on treatment and **67/127** on placebo had at least one adverse event by day 60. A [review of monoclonal antibodies](https://pmc.ncbi.nlm.nih.gov/articles/PMC9307485/#tbl0002) used 127/249 and **29/128**. Its denominators match the efficacy groups. The source of 29 in this row is unknown.

The same 13 inpatient trial rows give different 95% intervals in [Supplementary Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9307485.1/gr9_lrg.jpg) and [Figure 10A6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9307485.1/gr14f_lrg.jpg). Normal and Hartung–Knapp limits reproduce the two sets of figures. We cannot tell which software settings produced them.

| Inputs to the 13-trial calculation | Risk ratio | Normal limits | Hartung–Knapp limits |
|---|---:|---:|---:|
| Review rows | 1.306 | 1.022–1.668 | 0.995–1.715 |
| Change only 29 to 67 | 1.186 | 0.953–1.477 | 0.930–1.514 |
| Use both trial safety denominators as well | 1.185 | 0.952–1.477 | 0.929–1.513 |

The correction puts one inside both intervals. The review already rates this evidence very low certainty. The other twelve rows were held fixed.

## Two nalmefene comparisons change direction

Rows 6820 and 6831 of the [SMART Safety workbook](https://osf.io/download/whqd4/) cite a [six-month subgroup report](https://academic.oup.com/alcalc/article/48/5/570/209599). The event counts match that report's safety text and Table 4. The arm sizes and follow-up match a [different, 52-week trial](https://clinicaltrials.gov/study/NCT00811941?tab=results). Each fraction is possible on its own.

| Outcome, treatment versus placebo | Six-month subgroup | 52-week trial | Workbook |
|---|---|---|---|
| At least one serious event | 15/331 vs 12/327 | 35/501 vs 8/164 | 15/501 vs 12/164 |
| Withdrawal after an adverse event | 58/331 vs 26/327 | 43/501 vs 2/164 | 58/501 vs 26/164 |

For both outcomes the event proportion is higher on treatment in each source population and lower on treatment in the workbook. The [subgroup report's correction](https://doi.org/10.1093/alcalc/agt154) concerns baseline alcohol consumption.

The [original review's withdrawal plot](https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0183821.g003) used the 52-week trial counts correctly. Substituting the workbook row would change the eight-trial Peto odds ratio from **3.22 (2.46–4.22)** to **2.24 (1.74–2.90)**. Both intervals stay above one. This substitution measures sensitivity. The [dataset paper](https://doi.org/10.1016/j.dib.2023.109639) did not publish that estimate.

## What survives the check

The first two checks change whether the reported intervals exclude equal risks. We did not reassess formal certainty ratings. The third reverses two individual comparisons while leaving the eight-trial withdrawal result on the same side of one. None of these calculations establishes a change in treatment recommendations.
