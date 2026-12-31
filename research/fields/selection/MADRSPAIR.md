# Does a 50% response threshold change the apparent trial result?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FMADRSPAIR.md). Please use public evidence only.

From [601 depression-related records with posted results](PCTGRID.md), 26 had a p-bearing outcome title matching MADRS or Montgomery and response, respond or 50%. [The audit](madrspair.py) manually pairs the first listed primary MADRS total change and ordinary 50% response at the same visit. This was exploratory, with results visible during inspection. It does not enumerate other scales, unposted analyses, titles lacking these words or trials without p-values.

Excluded by inspection: secondary-only or no primary total-change pair (00798707, 00863798, 02978326, 03149991, 03207438), dose-response wording, sustained-only response or non-responder populations (01435759, 01473394, 02932943, 02943577, 03559192), incompatible four-arm and subgroup comparisons (02989727), and the comparator conflict below. Numbers are NCT suffixes. For multi-visit response analyses use week 14 matching the primary assessment. For 01360632 and 01360645 the second primary analysis uses the final protocol population. Its reported p-values are on the same side of .05 as the first for each dose.

| Registry p < .05 | Both | Neither | Change alone | Response alone |
|---|---:|---:|---:|---:|
| Same arm IDs, titles and follow-up, 14 trials | 9 | 14 | 1 | 3 |
| Also identical listed arm denominators, 10 trials | 7 | 8 | 0 | 3 |

Four trials contribute one discordant contrast each. Comparisons share controls and drug programmes. This counts reported p-values, with no new multiplicity correction. It does not compare effect sizes or test an interaction. Different modelling, adjustment, missing-data rules and analytic populations can change along with the endpoint. Matching denominators does not prove matching patients.

| Trial and treatment vs placebo | Change p | Response p | Reading |
|---|---:|---:|---|
| [Brexpiprazole](https://clinicaltrials.gov/study/NCT01052077?tab=results) | .1416 | .0339 | Response favours active treatment |
| [Brexpiprazole 1 mg](https://clinicaltrials.gov/study/NCT01360632?tab=results) | .0925 | .0248 | Response favours active treatment |
| [Vortioxetine 20 mg](https://clinicaltrials.gov/study/NCT01153009?tab=results) | .023 | .332 | Mean change favours active treatment, listed denominators differ |
| [TC-5214 4 mg twice daily](https://clinicaltrials.gov/study/NCT01197508?tab=results) | 1.000 | .005 | Response favours placebo, 54.0% vs 41.2% |

These are conditional summaries of symptoms. Neither answers whether patients regained control over daily activities. A reviewer retaining the smallest p-value without preserving direction would misread TC-5214.

## A different failure in structured evidence

In [NCT01727726](https://clinicaltrials.gov/study/NCT01727726?tab=results) the first primary analysis tags OG000 (brexpiprazole) and OG001 (quetiapine XR) with −1.48, p=.0078. The group estimates −6.04 and −4.86 differ by −1.18. With OG002 (placebo, −4.57), subtraction gives −1.47, consistent with −1.48 before rounding. The [published trial](https://doi.org/10.1080/03007995.2018.1430220) explicitly assigns −1.48 to brexpiprazole versus placebo. The quetiapine versus placebo result is −0.30, p=.66. Neither comparison establishes active-drug superiority over the other. Do not export this first structured edge as head-to-head evidence.

[Comparator screen and the FDA analysis population decision](ARMCHECK.md)
