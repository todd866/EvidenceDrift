# When an absolute risk exceeds 100%

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fseptum.md). Please use public evidence only.

The [WHO infertility guideline, chapter 8](https://www.ncbi.nlm.nih.gov/books/NBK620427/) discusses hysteroscopic surgery for a uterine septum. Its [decision table](https://www.ncbi.nlm.nih.gov/books/NBK620419/bin/webannexd-et12.pdf) contains an impossible **point estimate** for clinical pregnancy. A separate impossible **interval endpoint** reaches the main guideline.

## Four rows on two pages

All values below are per 1,000. Page numbers refer to the complete [Annex D PDF](https://iris.who.int/server/api/core/bitstreams/0ff8e20c-0f91-4eb0-8869-cd47b0d73ee8/content#page=82). Each value is a binary outcome per participant or per pregnancy.

| PDF page and evidence | Baseline | Printed excess | Implied total |
|---|---:|---:|---:|
| 82, trial live birth, second baseline | 700 | +525 upper limit | 1,225 |
| 82, unadjusted observational live birth per pregnancy | 700 | +896 upper limit | 1,596 |
| 82, unadjusted observational clinical pregnancy per participant | 500 | +585 point, +2,660 upper limit | 1,085 and 3,160 |
| 83, trial miscarriage | 300 | +1,143 upper limit | 1,443 |

The arithmetic follows from multiplying a fixed baseline by an estimated risk ratio, such as 500 × 2.17. A ratio can be valid in its study population and impossible at another baseline. With RR 2.17 the largest compatible control risk is about 461 per 1,000. Rounding cannot explain the excess. The [Lean proof](RiskCeiling.lean) checks the feasible range for a nonnegative increase. A feasibility bound does not repair the statistical interval or establish that a ratio transports.

**What reached the guideline?** The main text uses the trial's clinical pregnancy RR of 1.13 and a feasible increase of 65 per 1,000. It gives a miscarriage range extending to 1,000 additional events per 1,000. At the annex baseline of 300, at most 700 additional participants can experience the event. The annex and main text differ, but both upper limits are impossible at that baseline. The point estimate of 249 additional losses is feasible.

## Which trial analysis was used?

[Rikken et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8058590/) randomised 80 women. Table III reports 39 versus 40 in the analysis labelled intention-to-treat (ITT). Table V reports 36 versus 33 per protocol (PP). Recalculating from the event counts gives the following risk ratios and log-scale 95% intervals.

| Outcome | ITT | PP | WHO annex |
|---|---|---|---|
| Live birth | 0.88 (0.47–1.65) | 0.92 (0.48–1.75) | 0.92 (0.48–1.75) |
| Clinical pregnancy | 1.19 (0.77–1.82) | 1.13 (0.74–1.74) | 1.13 (0.74–1.74) |
| Pregnancy loss | 2.26 (0.86–5.90) | 1.83 (0.70–4.81) | 1.83 (0.70–4.81) |
| Preterm birth | 1.28 (0.37–4.42) | 1.15 (0.34–3.91) | 1.15 (0.34–3.91) |

All four annex rows list 80 participants. Each triple matches the 69-person PP calculation to two decimals. The primary article's printed intervals and recalculations differ in places. We used the counts throughout. The trial includes biochemical losses in pregnancy loss, while WHO labels the row miscarriage. Conditioning on protocol adherence can compromise the original randomisation. No direction of bias or reason for choosing PP follows from these data.

In the pregnancy-loss comparison, the raw PP control risk was 5/33, about 152 per 1,000. The observed difference was 126 per 1,000. In ITT, the corresponding numbers were 125 and 157. WHO's 249 applies the rounded PP ratio to an assumed baseline of 300. These answer different questions. Neither trial analysis excludes a risk ratio of one. We have not demonstrated a recommendation reversal.

## Screen coverage

The [screen](annex_screen.py) processed all six WHO annex PDFs. It recognised 143 baseline and point pairs and 132 pairs of interval limits. Eleven decimal RR or OR occurrences were left unparsed, including footnotes. Repeated baselines count separately. Layout, notation and text extraction limit coverage. This is not an error-rate estimate for the guideline. A conservative check allows rounding of ratios, baselines and printed changes and flags results outside probability-compatible bounds. The five flagged values above were checked against their rows. Other measures such as directly reported risk differences require separate review.

Screen output · [Trial reconstruction](septum.py) · Eight count-based calculations. The screen's computed column bounds treated risk at 1,000 for feasibility checking only. The implied column preserves the unmodified printed total.

[Which patients had the babies?](septum_scope.md) examines the trial population behind the recommendation.
