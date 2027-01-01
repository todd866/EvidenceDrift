# What connects ECT to sham in the depression response network?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBRIDGEAUDIT.md). Please use public evidence only.

[Chai et al. (2026)](https://doi.org/10.3389/fpsyt.2026.1962608) place transcutaneous auricular vagus nerve stimulation (taVNS) first for clinical response, with a SUCRA of 99.9%. Their only taVNS study explicitly used nonrandom allocation. Applying the review's stated randomised-only eligibility rule removes this treatment from the response network altogether.

There is a separate problem with the ranking. The 12 response studies listed in Table 1 form two disconnected groups. Figure 6A shows an additional connection that we cannot reconcile with those studies. Without a bridge or extra assumptions, those data cannot identify a common ranking across the two groups.

## Reconstruct the only taVNS comparison

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13748327/#T1) labels Rong 2016 an RCT using a random number table. [Supplementary Digital Content 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13748327.1/DataSheet1.docx) rates randomisation low risk. Reference 39 identifies [Rong et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828906/), whose title, methods and limitations identify a nonrandomised study. The sham group switched to active stimulation after week four. By week eight there was no concurrent sham group.

| Source | Active or experimental column | Sham or control column |
|---|---:|---:|
| Rong, Table 4, week-four responses | 24/88 | 0/60 |
| Rong, Table 4, week-four nonresponses | 64/88 | 60/60 |
| Chai, [Figure 3, page 8](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/pdf#page=8), events | 64/69 | 0/91 |

The plotted 64 equals the active nonresponse count. The denominators match the original enrolment totals in reverse arm order. This numerical correspondence does not establish how the row was generated. Adding 0.5 to all cells reproduces the plotted odds ratio of 2,146.09. Applying that same convention to the original week-four responses gives 45.96 with an extremely wide interval (2.73 to 772.54). Neither number supplies a randomised comparison. The forest plot and network model are separate analyses.

## The missing comparison

We matched all 12 Table 1 rows marked ① to Figure 3 by name and year. The [replay](bridgeaudit.py) checks those treatment pairs against the publisher's [XML](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/xml/nlm) when supplied as an argument.

* Three trials compare four ECT variants with one another. None has a sham arm.
* Nine compare sham with tDCS, tACS, VNS or taVNS. None has an ECT arm.

[Figure 6A, page 10](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/pdf#page=10) instead shows a 59-person BT ECT versus sham trial and four tDCS versus sham trials totalling 519. Only Huang 2023 has 59 observations in Figure 3. Table 1 and reference 49 identify tDCS. The other four tDCS rows total exactly 519 (80 + 120 + 146 + 173). This locates a possible coding discrepancy. The original network input would be needed to confirm it.

For a conventional contrast model, adding any constant to all four ECT log effects preserves every listed within-trial contrast. Each of the 4 × 5 comparisons between groups changes. Thus 20 of 36 pairwise comparisons have no path in the listed response data. Table 2 also prints a negative lower limit (−4.08) for the taVNS/VNS cell on a purported odds-ratio scale. That limit cannot be an odds ratio.

## What survives exclusion?

Section 3.5 calls all 691 controls sham recipients. Figure 3 includes 123 controls in the three active ECT comparisons. We reconstructed the random-effects calculation using the plotted orientation, a Mantel–Haenszel centre for Q and a DerSimonian–Laird variance estimate.

| Figure 3 sensitivity | Rows | Participants | Odds ratio (95% interval) |
|---|---:|---:|---:|
| As printed | 12 | 1,368 | 2.78 (1.50–5.16) |
| Exclude Rong | 11 | 1,208 | 2.20 (1.41–3.43) |
| Also exclude active ECT comparisons | 8 | 961 | 2.94 (1.83–4.72) |

The broad pooled association survives these exclusions. The last row combines different modalities, retains the other plotted counts without primary verification and contains neither ECT nor taVNS. It cannot validate the top rank. The authors themselves caution against inferring clinical superiority from rank and rate the evidence as low certainty.

This is a reconstruction of the published response evidence, not a rerun of the authors' network software. It concerns a different problem from the [earlier nested-report audit](AURICULAR.md). We have not established a change in a clinical guideline or any intent behind the discrepancies.
