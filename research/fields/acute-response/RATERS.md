# Would the same depression trial look positive on a different scale?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRATERS.md). Please use public evidence only.

**Source check.** These are the stored workbook results. A [subsequent audit](RATER_CHECK.md) reduces the robust count to 16 after recalculation and 15 after also excluding one inconsistent report.

In **17 of 91 trials**, at least one treatment comparison cleared a conventional statistical threshold on every available clinician scale and on no patient scale, or vice versa. Allowing a choice among scales raises the count to **20 trials**. No comparison produced statistically clear effects in opposing directions.

We reanalysed the [open aggregate workbook](https://osf.io/download/r8n2h/) behind a [2025 meta-analysis](https://doi.org/10.1017/S2045796025000095). The review estimated how much larger effects were on clinician scales on average. We asked how often a reader using a binary rule could reach a different verdict for the same treatment arms.

## All 283 post-treatment estimates

We matched study, both treatment labels and both detailed multi-arm labels, preserving empty labels. This yields 128 comparisons, each containing both rating types. A positive result here means the supplied Hedges g exceeds 1.96 times its supplied standard error. This reconstructs a nominal normal-interval rule. It does not reproduce each trial's primary analysis or measure clinical importance.

| Result for the same arms | All | Masked clinician | General adults |
|---|---:|---:|---:|
| All scales clear | 67 | 52 | 27 |
| None clear | 37 | 31 | 12 |
| Clinician only | 11 | 9 | 5 |
| Patient only | 9 | 9 | 3 |
| Depends on instrument within a rating type | 4 | 4 | 2 |
| Total | 128 | 105 | 49 |

Columns overlap. Comparisons can share participants. We count each study once for the headline even if it has several discordant comparisons. In 64 studies with only one comparison, four split each way and two depended on instrument selection. Of 92 comparisons with exactly one scale of each type and matching arm sizes, eight split each way. Equal counts do not guarantee identical respondents.

Only seven of 128 comparisons contained estimates on opposite sides of zero. A threshold crossing is not a test of the difference between two correlated estimates. At cutoffs of 1.645 and 2.576 the number of trials with a split robust to scale selection was 14 and 24 respectively. These are sensitivity checks, not a choice of preferred threshold.

## How a near-zero average hides disagreement

Average the scales within type, then the paired differences within study, then give each study equal weight. The clinician minus patient gap is +0.136 standardised units overall, −0.017 in general adults and +0.228 in specific populations. The published model reports approximately +0.12, 0.00 and +0.20 respectively. Despite near agreement on average in general adults, **7 of 34** such trials contain a robust threshold split. Even among masked comparisons the splits run nine each way.

## Why this cannot establish a clinician effect

Every one of the 31 instrument labels occurs under just one rating type. Even keeping the rating type fixed, 3 of 24 comparisons with two patient scales split, as did 1 of 3 with two clinician scales. Those small subsets cannot establish comparative rates.

[Lean](RaterAlias.lean) shows the identification problem in an additive model with unrestricted instrument effects. Any change to the proposed clinician coefficient can be cancelled by adjusting the effects of the clinician instruments. The fitted observations stay identical. This concerns the exact workbook labels and model assumptions. It leaves the descriptive difference between measurement packages intact.

A cleaner experiment would cross the same questions with different administration conditions, randomising the conditions while holding wording, recall window and scoring fixed. The [Mayuge reminder experiment](MAYUGE.md) comes closer to isolating one such change.

[Analysis](raters.py) verifies the workbook hash and enumerates the comparisons. The [source project](https://osf.io/jfwkr/) selects trials reporting both types. These counts cannot estimate selective reporting, intent or the rate across all depression trials. An audit of which scale each abstract foregrounded would require the original reports and prospective outcome specifications.
