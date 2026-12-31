# What does 0.06 mean for increased heart rate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEV_PULSE.md). Please use public evidence only.

[Huang et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087770/) labels the column generically. The Methods specify risk ratios for binary events. The increased-heart-rate row gives 0.06 (0.04–0.09). As a drug/placebo risk ratio that would indicate a 94% reduction. The authors' narrative says the event was more frequent with treatment. That direction agrees with each of six registry comparisons.

| Trial (non-serious event, people affected) | Drug by dose | Placebo |
|---|---|---|
| [Asnis](https://clinicaltrials.gov/study/NCT00969709?tab=results) |18/178, 11/179, 17/180|3/176|
| [Bakish](https://clinicaltrials.gov/study/NCT01377194?tab=results) |13/188, 11/188|0/186|
| [Gommoll](https://clinicaltrials.gov/study/NCT00969150?tab=results) |9/175|4/182|

These trials match the printed denominators. The paper gives 98/1,088 versus 13/544. The registries give **79/1,088 versus 7/544**. Repeating controls across doses reproduces 13 events, now over 1,082 entries. It leaves the 19 extra drug events unexplained. Event definitions or source versions could differ. The [Australian assessment, p 87](https://www.tga.gov.au/sites/default/files/auspar-levomilnacipran-161213-cer.pdf#page=87) reports higher rates with treatment in a broader safety pool. A reported adverse event, measured pulse change and tachycardia are separate outcomes.

[Lean](LevPulse.lean) verifies each direction and the positive-weight addition rule for cross-products. [Python](lev_pulse.py) combines arms within trials. The Mantel–Haenszel risk difference is +5.68 percentage points (approximate 95% interval +3.90 to +7.46 using plug-in binomial variances). The risk ratio is 5.28 (2.41–11.59) with a half-cell correction in the zero-control trial. A risk difference is a plausible explanation for the scale, but the interval, counts and heterogeneity do not all reproduce. Leave the published measure unresolved. Do not ingest it automatically as either metric.

## Does the control problem extend beyond withdrawals?

Screen of six nonsexual physical or sleep outcomes from Table 3. Extract the named registry term where available, supplementing the four US records with [Montgomery Table 3](https://www.psychiatrist.com/wp-content/uploads/2021/02/13187_efficacy-safety-levomilnacipran-sustained-release-moderate-severe-major-depressive-disorder-RCT-proo.pdf#page=6). Unlisted terms are omitted, never converted to zero. Threshold-based reporting limits interpretation. The other five printed risk ratios and confidence limits reproduce after repeating the control group per dose, with a model exception for tachycardia.

| Event | Printed RR (95% CI) | One comparison per trial using stated model rule |
|---|---|---|
| Nausea |3.80 (2.47–5.83)|3.64 (2.09–6.34)|
| Dry mouth |1.40 (1.11–1.76)|1.41 (1.07–1.85)|
| Headache |1.40 (1.18–1.66)|1.37 (1.13–1.67)|
| Insomnia |1.22 (0.86–1.73)|1.23 (0.84–1.82)|
| Tachycardia |3.12 (1.50–6.47)|3.31 (1.92–5.69)|

The printed placebo counts in these five rows match unique participants even though the estimates fit repeated comparisons. Headache has 269 drug events in the reconstruction versus 262 printed. For tachycardia I² is 42.6% with repeated controls. The stated rule below 50% gives 3.33 (2.10–5.30). Random effects reproduce the published numbers. Without the original analysis file this is a numerical reconstruction. None of these five intervals changes whether it includes one. See [withdrawals](LEV_SAFETY.md) for a different result under the same pooling rule.

[How do baseline status and ascertainment change the safety question?](LEV_SHIFT.md)
