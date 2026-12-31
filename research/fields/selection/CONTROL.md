# Does the comparison group change the apparent benefit of psychotherapy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCONTROL.md). Please use public evidence only.

The [Metapsy depression database](https://docs.metapsy.org/databases/depression-psyctr/) supplies 900 post-test estimates for 480 study IDs (1977–2024). [Pinned data](https://github.com/metapsy-project/data-depression-psyctr/tree/92cb46fb5aef1fa6ead13850d7887c3dc598d80d) by the Metapsy project, [ODC Attribution](https://opendatacommons.org/licenses/by/1.0/). [Exploratory analysis](control.py) of published summary data. The earlier [NIH analysis](NIH.md) may share trials with this collection.

## Between studies

Average the supplied Hedges' g values within each study ID, then weight IDs equally. Among 171 waitlist-only studies the mean was 1.022 (median 0.819). Among 220 usual-care-only studies it was 0.665 (median 0.504). The remaining 89 IDs have other or mixed control types. These are averages across studies, not a participant-weighted treatment effect. Each ID can combine instruments and interventions.

| Recruitment code | All rows score 4 | Waitlist IDs | Usual care IDs | Difference in mean g |
|---|---|---:|---:|---:|
| clin | no | 22 | 36 | +0.730 |
| clin | yes | 9 | 28 | +0.528 |
| com | no | 70 | 18 | +0.237 |
| com | yes | 40 | 17 | +0.200 |
| oth | no | 19 | 74 | +0.735 |
| oth | yes | 11 | 47 | +0.167 |

Weighting the six differences by combined stratum size gives +0.440 (95% bootstrap interval +0.261 to +0.636). Clipping study averages at ±2 gives +0.340 (+0.220 to +0.462). The analysis resamples IDs within cells 10,000 times holding stratum weights fixed. These intervals reflect sampling across IDs conditional on the observed database. Trial era, size, population, actual care received and publication selection remain possible explanations.

Four is the database's lowest risk category. Of 299 such rows, 226 have assessor code sr. Two rows from one ID have allocation concealment code zero despite a total of four. We retained the supplied score. This stratification alone cannot establish assessor masking or eliminate bias.

## Within studies

Only four IDs contain both controls. Their differences were +0.051, −0.109, +0.797 and +0.007. Mean +0.186, falling to −0.017 when the largest is omitted. [Lean](Real.lean) verifies the sign change under rounding. Requiring matching intervention type, intervention arm label, instrument and rating leaves three IDs and a mean of +0.246, falling to −0.029 without the largest. This is an influence diagnostic. There is no reason to discard the largest observation.

That observation is [Propst et al. (1992)](https://pubmed.ncbi.nlm.nih.gov/1556292/). Usual care was pastoral counselling for religious patients. The two controls had only 10 and 11 participants. Eight estimates per control share these people. The authors explicitly describe pastoral counselling as usual care. The label hides a substantive intervention. The four studies cannot establish a universal waitlist correction.

## Who rated the symptoms?

Within each study and comparator, average self-report and clinician estimates separately, subtract clinician from self-report and average gaps within ID. Among 107 IDs with both, 63 gave smaller self-report effects. The mean difference was −0.120 (95% study bootstrap interval −0.205 to −0.035), median −0.044. Matching intervention and arm labels retained 107 IDs and the same mean. Restricting clinician rows to assessor code 1 retained 86 IDs, mean −0.124. Instruments and available respondents may differ. This contrast cannot tell us which observer was more accurate or whether either scale tracks lasting function.

[Can the choice of scale change apparent success?](SCALE.md)
