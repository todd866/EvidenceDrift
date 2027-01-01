# Which baseline produced the savings attributed to antidepressant treatment?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FATWORCBASE.md). Please use public evidence only.

The reported week 52 difference between two groups in the [Canadian AtWoRC economic analysis](https://doi.org/10.1017/S1092852919000853) falls from **C$58.58 to about C$26.41 per week** when each group's improvement is measured from its own starting point. The published comparison includes a difference that was already present before treatment.

## Reconstructing Table 4

The authors estimated productive hours from absence and self-reported limitations while working. They valued each hour at C$26.68 in 2017 dollars. One group started vortioxetine as the first antidepressant for the episode. The other switched after an inadequate response. [Table 4](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S1092852919000853:S1092852919000853_tab4.png) gives the following hours per week.

| Group | Baseline | Week 52 | Published gain | Week 52 minus own baseline |
|---|---:|---:|---:|---:|
| All | 19.14 | 23.29 | 4.15 | 4.15 |
| First treatment | 19.79 | 24.40 | 5.26 | 4.61 |
| Switch | 18.58 | 22.20 | 3.06 | 3.62 |

Subtract the published gain from the week 52 value in **every row** and the answer is 19.14. A common reference answers how far each group ended above the whole cohort's starting level. The Results describe improvements compared with baseline, and I found no explanation for using a common reference in the subgroup rows.

The paper reports C$140.32 and C$81.74. The within-group calculations give approximately C$122.99 and C$96.58. Allowing half a hundredth of an hour of rounding in each of four entries puts the gap at C$25.88–26.95. The whole-cohort weekly result survives this check. Neither comparison adjusts for differences in who started or switched.

## Would the annual ranking change?

[Figure 1](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S1092852919000853:S1092852919000853_fig1.png) and the accompanying text report annual gross gains of C$6,459 and C$4,910. The difference is C$1,549. The intermediate weekly inputs are missing from the table. Two sensitivity calculations use the paper's linear interpolation between visits, sum weeks 1 through 52 and hold the reported follow-up hours fixed.

* If only the last visit used the common baseline, correcting the ramp from week 39 to week 52 leaves about C$1,323 in favour of first treatment.
* If every visit from week 4 onward used it, the correction accumulates over 50.5 equivalent weeks. Subtracting 50.5 × C$26.68 × 1.21 gives a gap of **−C$81**, now favouring switch. Rounding alone leaves this scenario negative.

These are conditional calculations. The visit-level subgroup inputs or the calculation sheet would settle which reference was used over time. There is no demonstrated reversal of the annual result.

## A separate question about missing responses

[Table 3](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20200608141035943-0863:S1092852919000853:S1092852919000853_tab3.png) and its footnote describe 43 missing week 52 observations among 96 switch patients. The displayed formula weights the observed mean and the baseline mean. If those 43 imputed scores averaged the group's baseline of 13.6 and the combined mean was 8.1, the combined standard deviation must be at least **4.86** even allowing for rounding. The table gives 4.11 and the text gives 4.12.

The bound uses only variation between the two groups. With zero variation inside each group, the population SD is the difference between the imputed and combined means times √(43/53). Any within-group variation increases it. An SD calculated on observed cases alone, or carrying forward individual baselines with a different missing-group mean, could explain the mismatch. The distinction matters when reusing the SD.

## What can the savings estimate establish?

The authors disclose funding from Lundbeck Canada and explicitly acknowledge the lack of a comparison arm. The estimated C$4,550 annual gain after drug costs compares with baseline. The study cannot identify the incremental return from choosing vortioxetine over another treatment. The [separate randomized trial](CONNECTWLQ.md) measured productivity over eight weeks and cannot supply that missing year-long comparison.

[Reproduction code](atworcbase.py) checks hashes of the publisher's table and figure images and calculates the bounds from manually transcribed aggregates. The estimates describe modelled productivity, not audited payroll savings.
