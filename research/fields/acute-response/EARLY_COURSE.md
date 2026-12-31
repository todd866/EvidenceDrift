# Did early improvement last in two adolescent depression trials?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEARLY_COURSE.md). Please use public evidence only.

In TADS, combination treatment ranked below CBT alone for maintaining remission among early remitters and above it for reaching and maintaining it among all assigned. The same 25 and 14 adolescents supply the numerators. Changing who gets counted in the denominator reverses the ranking.

These two trials were selected because they publish linked counts. They cannot estimate how often this happens across psychiatry. Neither reports exactly the same first-event measure as the [adult trial](HUS_VERSIONS.md). They let us ask a different question about the fate of early improvement.

## TADS

[Tables 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2843506/) give randomized totals, week 12 remission (CDRS-R ≤28) and retention of that status at weeks 18, 24, 30 and 36. Placebo was opened after week 12 and excluded from this analysis.

| Initial assignment | Remitted at 12 | Remitted at all five visits | Maintained among early remitters |
|---|---:|---:|---:|
| Fluoxetine plus CBT | 40/107 | 25/107 (23.4%) | 25/40 (62.5%) |
| Fluoxetine | 25/109 | 15/109 (13.8%) | 15/25 (60.0%) |
| CBT | 18/111 | 14/111 (12.6%) | 14/18 (77.8%) |

The combination advantage over CBT alone fell from 21.17 to 10.75 percentage points. Because the second endpoint is nested in the first, the difference between these gaps is exactly the contrast for early remission without documented maintenance, 15/107 minus 4/111, or **10.42 points** (approximate 95% interval 2.90 to 18.55). Against fluoxetine alone the corresponding reduction was 4.84 points (−3.87 to 13.69).

More early successes create more opportunities to lose that status. The conditional ranking cannot tell us whether CBT alone better protects the same kinds of patients. The study found no significant between-group difference in conditional recovery. A missed criterion need not mean clinical relapse. Later recovery is also possible. The authors' modeled week 36 remission estimates were 60%, 55% and 64% respectively.

The methods describe week 18 continuation remitters as excluding week 12 remitters. Table 3 also shows 70 early remitters still remitted at week 18. If the 115 in its second block are all week 18 remitters, those 70 overlap. If they are new remitters, the implied total is 185/327, far above the roughly 40% implied by the arm-specific modeled rates. Modeled rates cannot settle the raw count. We use only the first block and never add the two.

## TORDIA

In adolescents who had already failed an SSRI trial, [acute response](https://pmc.ncbi.nlm.nih.gov/articles/PMC2277341/) required clinician-rated improvement and at least a 50% symptom score reduction. The [24-week report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3257891/) assessed relapse as at least two consecutive weeks of probable or definite depressive disorder. Follow-up after week 12 allowed treatment changes.

| Outcome | Medication switch plus CBT | Switch alone | Difference in percentage points (95% interval) |
|---|---:|---:|---:|
| Response at week 12 | 91/166 | 68/168 | +14.34 (3.63 to 24.60) |
| Responded, assessed after week 12, no recorded relapse through the available week 24 follow-up | 66/166 | 57/168 | +5.83 (−4.48 to 15.98) |
| Remission by 24 weeks, last observation carried forward | 61/166 | 69/168 | −4.32 (−14.60 to 6.08) |

The second row is our reconstruction. Of 86 and 67 assessed responders, 20 and 10 relapsed. Assigning every possible outcome to the five and one unassessed responders moves the second gap between +5.24 and +8.84 points. That range addresses only six missing classifications. It does not account for incomplete observation among those assessed or sampling uncertainty. No recorded relapse is a weaker requirement than maintained remission. The third row includes later remitters and uses a different instrument and duration criterion. Its negative estimate does not establish harm.

The [72-week paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3070064/) describes 33 later relapses among the 130 remitters. The text changes the order of the percentages across adjacent comparisons. Allowing 0.1 percentage point tolerance around 31.2% and 20.3%, the unique allocation for those denominators is 19/61 and 14/69. This gives 31.15% and 20.29% to two decimals and reproduces χ² = 2.02. These are inferred counts. Only 164 of 334 were assessed at week 72. Subtracting recorded relapses cannot count those known to have remained well.

## What a clinical summary should preserve

State the time window, who qualified for follow-up, how gaps were handled and whether the result concerns symptoms, functioning or absence of an episode. A patient might value rapid relief even if the advantage later narrows. Neither trial measures all of those priorities in a single endpoint.

[Python](early_course.py) uses unadjusted Newcombe intervals from Wilson limits, without adjustment for sites, multiple comparisons or model-based missingness. The comparisons are exploratory. [Lean](EarlyCourse.lean) checks the ranking reversal and six-person bounds under the supplied counts. Two AI readers checked the source counts independently. No human review or participant data reanalysis is claimed.
