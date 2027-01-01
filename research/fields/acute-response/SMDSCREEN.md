# When the abstract changes which side of zero a result falls on

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSMDSCREEN.md). Please use public evidence only.

For standard-dose milnacipran and pain intensity, [Cochrane’s public summary](https://www.cochrane.org/evidence/CD014682_how-effective-are-antidepressants-used-treat-chronic-pain-and-do-they-cause-unwanted-effects) gives a 95% interval of −0.39 to **+0.06**. The [full review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10169288/) gives −0.39 to **−0.06** for the same dose, four studies and 1,866 participants. An automated reader extracting whether the interval excludes zero would return opposite answers. Both sources characterize the estimated effect as small. This is a pain endpoint, not evidence for treating depression.

## Screen and denominator

The [checker](smdscreen.py) searched Europe PMC for MED records in the Cochrane Database of Systematic Reviews, first published in 2000–2025, mentioning depress* in title or abstract and SMD in the abstract. It returned 278 records. A strict parser found 523 distinct two-decimal standardized mean difference (SMD) tuples with a nearby participant count in 120 abstracts. These include other diseases and endpoints. Versions and endpoints are not independent. A tuple consists of PMID, N, estimate and both limits. The script fingerprints the sorted tuples and reports drift. The links and full-text figures below were checked manually.

Seven estimates from six abstracts failed the midpoint check. For a symmetric interval rounded to hundredths, twice the estimate can differ from the sum of its limits by at most 0.02. Asymmetric intervals can be legitimate. **All seven flags had different corresponding table values.** One changes zero inclusion. Three change the point estimate's sign while leaving intervals spanning zero.

| Review and table locator | N | Abstract → table |
|---|---:|---|
| [Antidepressants for pain](https://pmc.ncbi.nlm.nih.gov/articles/PMC10169288/), pain intensity, milnacipran standard | 1866 | Upper limit +0.06 → −0.06 |
| [Borderline personality disorder](https://pmc.ncbi.nlm.nih.gov/articles/PMC9662763/), 1.1.2 antidepressants | 87 | Estimate −0.27 → +0.27 |
| [Same review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9662763/), 1.1.3 mood stabilisers | 265 | Estimate −0.07 → +0.07 |
| [Prevention in humanitarian settings](https://pmc.ncbi.nlm.nih.gov/articles/PMC8094402/), 1.5 child depression | 746 | Estimate −0.01 → +0.01 |
| [Music therapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC6486188/), short-term patient-rated depression versus psychological therapies | 131 | Lower limit −3.75 → −3.57 |
| [Meditation](https://pmc.ncbi.nlm.nih.gov/articles/PMC10867897/), 2.4 anxiety change | 533 | Upper limit −0.41 → −0.47 |
| [Control interventions](https://pmc.ncbi.nlm.nih.gov/articles/PMC8979177/), psychological placebo, 17.10 and 22.2 | 1656 | Estimate −0.49 → −0.47 |

## Three separate precision flags

The [minimum-width test](CLIMBPRECISION.md) assumes one independent two-arm RevMan SMD per sample. We checked each flag against the review before interpreting it.

* [Psychosocial groups for people living with HIV](https://pmc.ncbi.nlm.nih.gov/articles/PMC5461871/), mindfulness and anxiety at follow-up. The abstract gives 62 participants. Analysis 2.2 and the findings table give 162. Using 162 clears the flag.
* [Cannabis medicines for cancer pain](https://pmc.ncbi.nlm.nih.gov/articles/PMC10241005/), synthetic THC versus codeine. The abstract attaches five trials and 126 participants to the estimate. Analysis 3.1 lists two studies and 194 observations under the participant heading. Crossover designs complicate this comparison. We cannot equate observations with distinct people.
* [Present-centered PTSD therapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC6863089/), 12 months. Both sources give 728 participants and 0.17 [0.03, 0.31]. The width is marginally below the simple bound even allowing rounding. The table does not establish the variance inputs. This remains unresolved.

These are discrepancies between representations. The screen cannot establish which value the underlying trials support, how often unflagged records contain errors, or whether any decision changed. Six of 120 matched abstracts had a verified midpoint discrepancy. This fraction cannot be extrapolated to all Cochrane reviews. For an evidence system, retain dose, outcome, time, contrast, version and table location alongside the abstract. Hold conflicting values for reconciliation before inferring direction or zero inclusion.
