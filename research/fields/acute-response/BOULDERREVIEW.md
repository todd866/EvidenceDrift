# Four long-term bouldering trials or two sets of patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERREVIEW.md). Please use public evidence only.

A [2025 systematic review](https://doi.org/10.1186/s12888-025-07292-3) gives high certainty to sustained improvement in depression after indoor bouldering. Its long-term bouldering row in Table 4 lists **367 participants across four RCTs**. The four cited reports trace to two study populations with **264 enrolments**. The difference matters because a follow-up of the same people cannot independently replicate the earlier result.

## Follow the waves

| Review reference | Table 3 participants | What the report covers |
|---|---:|---|
| 32, Luttenberger 2015 | 51 | Pilot waves 1–2 |
| 33, Stelzer 2018 | 56 | Pilot waves 3–4 |
| 67, Schwarz 2019 | 108 | The four pilot waves combined |
| 53, Luttenberger 2022 | 156 | Bouldering and group CBT arms of a subsequent trial |

[Schwarz et al.](https://doi.org/10.1016/j.heliyon.2019.e02929) explicitly identify both earlier publications in the introduction and report 108 assignments in the results. The two earlier counts sum to 107. We use the combined report's 108 and leave the one-person difference unresolved. Even the unadjusted Table 3 sum is 371, four above Table 4. We cannot recover the reviewers' calculation from their tables.

The review recognizes another overlap. [Karg et al.](https://doi.org/10.1186/s12888-020-02518-y) compared 79 bouldering participants with 77 exercise participants. [Luttenberger et al.](https://doi.org/10.1111/bjc.12347) compared the same bouldering arm with 77 CBT participants. Both contrasts are informative. Together they represent 233 people.

| Scope | Review | Reconstructed enrolments |
|---|---:|---:|
| Long-term bouldering | 367 | 108 + 156 = 264 |
| Short-term bouldering | 367 | 108 + 233 = 341 |
| Entire review including two other climbing studies | 471 | 341 + 60 + 40 = 441 |

These are report-based counts assuming separate cohorts do not share participants. They do not count observed follow-up measurements. The [source check](boulderreview.py) verifies both tables and the primary reports against pinned public XML. It cannot identify individual participants or explain the extraction process.

## What survives?

The review accurately flags that the waitlist also received treatment before long-term assessment. A sustained reduction from baseline is compatible with its observations. None of the four reports supplies a long-term untreated comparison. The one independent active comparison at that horizon is group CBT. The review rates that comparison **low certainty** and reports no significant difference. The trial itself tested [noninferiority against an estimated margin](BOULDERMARGIN.md), a different question.

The review did not pool these effects in a meta-analysis. There is no pooled effect to reverse. The discrepancy concerns how much independent evidence appears to support the high-certainty judgment. The authors consider study count when assessing imprecision, but give no deterministic rule for this change. A replacement grade would require reassessment. For an evidence graph, link each outcome to its recruitment waves, treatment arms and time before counting replications.
