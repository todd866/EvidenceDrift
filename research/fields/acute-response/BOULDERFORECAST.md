# Can individual symptoms improve a forecast while the predicted sum stays fixed?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERFORECAST.md). Please use public evidence only.

Yes, modestly, in this sample. In 119 participants with complete scores, two shared coefficients for earlier symptom patterns reduced average squared prediction error for seven later items by **2.9% on the PHQ-9 and 4.5% on the MADRS**. Every person's predicted sum over those seven items stayed unchanged. The benefit came entirely from predicting which difficulties would account for that sum.

The [trial](https://doi.org/10.1111/bjc.12347) compared bouldering psychotherapy and group CBT. This is an exploratory reanalysis of [public individual data](https://doi.org/10.5281/zenodo.5645184). It tests whether the [opposing symptom movements](BOULDERITEMS.md) have a predictive counterpart. No model here selects a treatment.

## What the models knew

At treatment end, the baseline model knew the assigned arm and both full depression totals at entry and treatment end. It predicted each item separately one year later. Each prediction excluded that participant from training. We used the seven approximate item pairs documented in the [earlier analysis](BOULDERITEMS.md). The matched subset includes mood, interest, sleep, energy, appetite, concentration and thoughts of death or self-harm.

The shared model takes each earlier item minus that person's mean over the seven items at that visit. It removes the part predicted by the baseline controls, then learns one coefficient for entry and one for treatment end across all seven items. These additions sum to zero for each participant. The code checks that equality. The models predict numeric scores without rounding or clipping.

| Earlier profile used | One-year outcome | Baseline mean squared error | Shared model | Error reduction | People with lower error |
|---|---|---:|---:|---:|---:|
| PHQ | PHQ items | 0.8428 | 0.8185 | 2.89% | 68/119 |
| MADRS | MADRS items | 1.7838 | 1.7040 | 4.47% | 75/119 |
| MADRS | PHQ items | 0.8428 | 0.8344 | 1.00% | 65/119 |
| PHQ | MADRS items | 1.7838 | 1.7585 | 1.42% | 70/119 |

The scales use different point ranges. Compare errors within rows. Dropping the final pair from the profile and target while retaining full totals left same-scale gains of 2.39% and 4.59%. Fitting in one treatment arm and predicting the other without an arm indicator gave same-scale gains of 3.90–5.26% and cross-scale gains of 1.53–2.08%. The arms share a study setting.

## Where extra information failed

First we estimated two separate item coefficients per domain and centred the seven forecast adjustments to keep the sum fixed. Using the other instrument's history **increased** error by 1.12% for PHQ and 1.13% for MADRS. In each direction fewer than 100 of 5,040 possible mappings scored as well as the chosen pairing. Beating scrambled mappings was easier than beating the model using totals. The shared model was developed after seeing these results. Its performance needs a new cohort for confirmation.

We also predicted the full totals directly. We added all 38 earlier item scores, scaled by their possible maxima, to the unpenalized controls and selected a ridge penalty by leave-one-out error inside each training set. Squared error rose 1.68% for PHQ and fell 3.04% for MADRS. The symptom information did not uniformly improve total-score forecasts.

## Limits

The analysis uses complete data for 119 of 156 participants. Later treatment could change, including CBT participants attending bouldering sessions. The person-level split may retain peers from the same therapy group. Shared response habits, interviewer effects or stable symptom differences could all aid prediction. The analysis does not establish clinical importance, validate a risk assessment, or show that a decision based on these forecasts would help patients.

[Code](boulderforecast.py) checks the dataset hash and predictions against direct refitting of the baseline model. It prints aggregate results only.
