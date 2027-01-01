# How did 24 people supply 96 places in a psilocybin safety analysis?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPSISAFETY.md). Please use public evidence only.

A [2026 review in Psychiatry International](https://doi.org/10.3390/psychiatryint7030137) describes a follow-up correctly in its text. Its two safety forest plots give that follow-up and the original report separate weights. Each row contributes 24 people on each side. Together they account for **46.0% of the displayed weight for any adverse event** and **34.8% for severe events**.

## Follow the people

[Davis et al.](https://pubmed.ncbi.nlm.nih.gov/33146667/) randomised 27 people. The 24 completers split into 13 immediate and 11 delayed participants. Both groups eventually received two doses. [Gukasyan et al.](https://doi.org/10.1177/02698811211073759) followed those same 24 people to 12 months. The original randomisation concerned timing. It did not allocate two independent groups of 24 to different doses.

* [Figure 6](https://mdpi-res.com/psychiatryint/psychiatryint-07-00137/article_deploy/html/images/psychiatryint-07-00137-g006.png) shows 0/24 against 0/24 twice.
* [Figure 7](https://mdpi-res.com/psychiatryint/psychiatryint-07-00137/article_deploy/html/images/psychiatryint-07-00137-g007.png) shows 24/24 against 24/24 for Davis in the lower dose group and 20/24 against 20/24 for Gukasyan in the higher dose group. Both rows contribute exactly zero risk difference. The two subgroups share a cohort.

Separate sessions could provide useful repeated observations. Their covariance and the exposure behind each control count would need to be specified. Neither plot supplies that information. The 96 denominator places are not 96 distinct participants.

## What changes when the comparison must be between independent arms?

Risk differences below are experimental minus comparator, in percentage points. We retained all other plotted inputs unless explicitly varied. Dropping only the follow-up tests repetition across reports. Dropping both rows also addresses the lack of independent 24-person arms within each report.

| Any adverse event | Difference | Normal 95% interval | Two-sided p |
|---|---:|---:|---:|
| Figure 7 reproduced | +9.76 | −3.30 to +22.82 | .143 |
| Omit Gukasyan alone | +12.46 | −4.68 to +29.59 | .154 |
| Omit both rows | +17.26 | +6.06 to +28.47 | .0025 |
| Omit both and use Goodwin's 1 mg comparator | +21.78 | +10.73 to +32.82 | .00011 |

The review describes 1 mg as the Goodwin control. Its two plots instead match the **10 mg** arm. [Goodwin Table 3](https://doi.org/10.1056/NEJMoa2206443) gives day-one counts for 25, 10 and 1 mg respectively of 48/79, 35/75 and 30/79 for any event and 3/79, 6/75 and 1/79 for severe events. Comparing two active doses is legitimate but asks a different question. Severe events are distinct from serious adverse events.

The severe-event estimate moves from −0.80 points to −1.22 after removing both rows, then to +1.24 using 1 mg. All three intervals include zero. The original high-dose subgroup for any event already had a positive estimate (p = .041). Removing the follow-up alone does not explain away that signal.

## What survives the choice of statistical method?

The [calculation](psisafety.py) uses manually transcribed counts, a Mantel–Haenszel centre for heterogeneity, a moment estimate of between-study variance and inverse-variance random effects. For boundary counts we add half to each cell for the variance only. It reproduces both plots' displayed overall weights, Q statistics and p values.

With three rows remaining, modified Hartung–Knapp intervals using a variance multiplier of at least one and two degrees of freedom are **−7.33 to +41.86** points and **−2.47 to +46.02** with the 1 mg comparator. Both include zero. The conventional significance change depends on the interval method. Different controls, event ascertainment and exposure periods further limit pooling. We have not validated every remaining event count. These are sensitivity analyses of the published plots, not replacement estimates of clinical risk.

The review should identify the source of each control count, link follow-ups to their trial and report independent comparisons separately from repeated sessions. The figures establish a problem with the analysis. They do not establish intent.
