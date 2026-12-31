# Did the online programme harm the people who used it?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSPOT_UPTAKE.md). Please use public evidence only.

[Simon's team](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848197/) found more recorded self-harm after random assignment to outreach offering online skills training than after assignment to usual care (hazard ratio 1.29, 97.5% CI 1.02–1.64). That matters for a health system deciding whether to send these invitations. Attributing the excess to using the skills requires a different comparison.

## Which programme engaged more people?

[Table 2](https://gwern.net/doc/psychiatry/2022-simon.pdf#page=6) gives these counts among people with follow-up, as a fraction of the entire analysed arm.

|Participation|Online skills (6,227)|Care management (6,230)|
|---|---:|---:|
|Ever engaged|2,416 (38.8%)|1,927 (30.9%)|
|Beyond three months|767 (12.3%)|1,612 (25.9%)|
|Beyond six months|268 (4.3%)|1,392 (22.3%)|
|Beyond nine months|117 (1.9%)|1,049 (16.8%)|

The ranking reverses by three months. A website visit, message to the coach or telephone encounter could count for online skills. Care management counted a study risk assessment, message or telephone encounter. Of those ever engaged, 31.7% versus 83.7% stayed engaged beyond three months under the respective definitions. These counts cannot tell us who mastered or practised a skill. Neither programme here represents comprehensive DBT.

In both arms those engaging briefly had the highest observed risk in post hoc comparisons. Baseline characteristics differed across uptake groups. An event can also precede disengagement. The original authors explicitly caution against treating engagement as randomly assigned. A system rewarded for first contact would rank these offers differently from one rewarded for sustained contact, even before asking about health outcomes.

## How much rests on the effect of an invitation?

Use only the recorded first-event fractions, 206/6,227 versus 162/6,187. Their difference D is 0.690 percentage points. This exercise models a binary event recorded during available follow-up. It neither estimates an uncensored 18-month risk nor reproduces the adjusted time-to-event analysis.

Assume a common population mix in both arms, using p = 2,416/6,227 as the fraction who would ever engage if assigned outreach. Let A be the effect of assignment on the recorded event in that group and B the effect among everyone else. Treat observed fractions as exact inputs for sensitivity analysis, ignoring sampling uncertainty.

    D = p × A + (1 − p) × B

|Assumed B, percentage points|Implied A, percentage points|
|---:|---:|
|0|+1.778|
|+1.127 (rounded)|0|
|+1.500|−0.588|

Zero assumes no net change among non-engagers. They include 232 people classified as never offered, 799 active declines and 2,780 nonresponses. Contact itself could affect help-seeking or recording. The table establishes no such mechanism. Even A is an effect of assignment among would-be users, not a pure effect of doing exercises.

## Why more usage logs cannot fill in the control arm

Usual care provides no label for who would have engaged. Standardising its crude fraction to 6,227 yields 163.047 expected records. If between 1 and 163 of the 206 skills-arm events occurred among users, distributing that control mass between the two unobserved groups permits either sign of A. At 164 or more the sign must be positive in this model. [Lean proves the boundary](SpotUptake.lean) under these aggregate constraints alone.

The [exact calculation](spot_uptake.py) also constructs both scenarios with 100 of 206 events assigned to users purely for illustration. That split is synthetic. I could not verify the participation-specific counts from supplementary eTable 9 and do not claim either constructed scenario matches that table. The missing control labels are a separate limitation.

A direct design would randomise comparable supportive contact with and without the skills component. To study continuation, randomise added support at a fixed follow-up among eligible participants and count subsequent outcomes separately from earlier ones. Preserve the original assignment comparison for the safety of the whole outreach policy.

Related audit of how the trial entered the US evidence review
