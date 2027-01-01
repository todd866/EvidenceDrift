# How much of the depression benefit of health coaching survives a check of the trial rows?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOACHING.md). Please use public evidence only.

A [review of coaching for chronic illness](https://pmc.ncbi.nlm.nih.gov/articles/PMC10964774/) reported improvements in depression at three, six and twelve months. One trial accounts for most of the size of the first two estimates in a leave-one-out comparison. At twelve months two different trial labels carry identical values. Counting that set of numbers once moves the interval across zero.

| Months | Reconstructed Cohen d (95% CI) | Sensitivity analysis | Refit d (95% CI) |
|---|---|---|---|
| 3 | 0.667 (0.130 to 1.204) | Omit diabetes trial | 0.115 (0.006 to 0.223) |
| 6 | 0.723 (0.199 to 1.247) | Omit same trial | 0.153 (0.002 to 0.304) |
| 12 | 0.415 (0.090 to 0.739) | Count identical row once | 0.339 (−0.013 to 0.691) |
| 12 | Same | Set aside both rows we could not reconcile with their primary tables | 0.345 (−0.220 to 0.911) |

Positive favours coaching. These are sensitivity analyses. Recovering a corrected estimate would require the original extraction and comparable outcome definitions. Crossing zero means the interval admits no difference as well as benefit.

## One population changes the apparent size of the benefit

We followed the [large estimate in a depression database](RELEASE_SD.md) to [Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1794/10964774/d3d6d810b994/nihms-1979020-f0003.jpg). The review used different inputs from that database. Its [diabetes trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4979825/) contributes 80 of 1,522 participants at three months and 80 of 1,734 at six. Its d values are 14.18 and 16.28. The other fourteen rows across those panels range from −0.09 to 0.47.

We removed each row in turn and re-estimated between-study variance each time. Only removing this trial reduces the point estimate in either panel. The reductions are 83% and 79%. Both intervals still narrowly exclude zero. The review itself discusses severe baseline depression and inpatient care as possible explanations and rates much of its evidence low or very low certainty. A genuine effect in this setting could still be a poor guide to ordinary outpatient coaching.

## Which trials supplied the twelve-month observations?

The six numbers below are experimental and control arm counts, means and SDs, in figure order.

* Jolly 2018 and Varney 2014 at twelve months both show **35, 1, 7.7490 vs 36, −4, 7.0113**. [Trial Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5998171/) gives 228 and 270 HADS depression observations at twelve months, with scores 3.3 and 3.8.
* Nguyen 2019 at twelve months matches Varney 2014 at six months, **38, 1, 7.8088 vs 43, −2, 7.2874**. [Trial Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6704745/) gives 183 and 164 PHQ-8 observations at twelve months, changes −0.06 and −0.30. Lower is better. The coaching arm improved less numerically. The reported contrast includes zero.

Visit scores and changes are different quantities. Neither a sign reversal nor changing between those quantities explains the sample counts. The figure alone cannot establish participant overlap or how the matches arose. Even omitting just the second row gives 0.440 (−0.006 to 0.887). The result is sensitive to more than one deletion.

## Where did the claim go?

A [2026 single-arm pilot](https://humanfactors.jmir.org/2026/1/e92448) cites the review as reference 33 in its rationale for stand-alone coaching for mental health. That is evidence of uptake. The pilot combines coaching with digital CBT and cannot isolate the contribution of coaching. A [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/37738790/citations?format=json&pageSize=500) returned 21 records on 1 January 2027. No title identified a guideline or consensus statement. This limited check cannot establish whether care changed.

## Checks and limits

[Python](coaching.py) transcribes all twenty rows at the three positive time points. The DerSimonian–Laird fit with Cohen d, exact small-sample variance and normal intervals reproduces all three figure estimates, interval endpoints and τ² values to printed precision. The six-month abstract interval differs slightly from the figure. [Lean 4.36.0](Coaching.lean) checks the twelve-month interval change again in rational arithmetic using the printed d values and widths divided by 3.92. It proves a conditional arithmetic result only.

Figure SHA-256 `102d3a6e5e118efe17baeb16161cb90ba0127d4cf673e58ce3b8f5a02ab47edd`. Two AI systems checked the matches using the image, OCR and trial table extracts. The second reader correctly flagged both numerical matches but attributed them to OCR and misread the PHQ direction. Direct image inspection and the scale direction in Table 4 resolve both. No human verification recorded.
