# Who changes course when a payer challenges a prescription?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FLETTERS.md). Please use public evidence only.

[Medicare randomised 5,055 high-volume primary care prescribers](https://pubmed.ncbi.nlm.nih.gov/30073273/) to three peer-comparison letters announcing review or a control letter. No authorisation block was imposed by the trial. Preintervention diagnoses supplied proxies for likely low-value prescribing (dementia without the named major psychiatric illnesses) and guideline-concordant prescribing (schizophrenia, bipolar disorder or major depression without dementia). Neither label establishes a particular patient's indication, dose, wishes or net benefit.

## Follow medication beyond the targeted prescriber

[Supplement 2, page 8](https://sacarny.com/wp-content/uploads/2018/12/SBLTYA-Quetiapine-RCT-supp2.pdf#page=8) reports adjusted intervention effects on nine-month quetiapine days per baseline patient. Source breakdowns were exploratory.

| Claims classification | N | Baseline prescriber | Other nonpsychiatric | Other psychiatric | All sources |
|---|---:|---:|---:|---:|---:|
| Likely low value | 23,490 | −9.38 | −0.12 | +0.02 | −9.43 |
| Guideline concordant | 25,680 | −7.18 | +0.94 | +1.92 | −4.46 |

The other-source increase of 2.86 days is 39.83% of the 7.18-day reduction. The direct all-source estimate implies 37.88% attenuation. The authors explain that adjustment variables differ across models. Treating the columns as an accounting identity would create a spurious discrepancy. The psychiatric increase has nominal p=.022 in the second group. Comparing that with a nonsignificant result in the first group does not test interaction. For their 1.90-day difference the standard errors 0.84 and 0.37 permit a worst-case normal interval of −0.47 to +4.27 with unknown covariance. This is a sensitivity bound, separate from the reported between-group test of percentage reductions in total receipt (p=.01).

[Lean](Real.lean) constructs two allocations with the same source totals. One restores all replacement days to the person losing supply. The other sends them all to someone else. Even exact aggregate totals cannot distinguish those cases. The reported estimates are adjusted group differences, further removed from individual trajectories. [Checks](letters.py) use manually transcribed eTable 3 values with a PDF hash and extract the later results from archived XML.

## What happened to patients?

A [2024 secondary analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11046341/) of the same experiment examined 92,874 people with dementia. In nursing homes the adjusted cognitive score difference was 0.01 (95% CI −0.01 to 0.03) and agitation or reactive behaviour differed by −0.2 percentage points (−1.2 to 0.8). These measures were unavailable in the community group. This is reassuring for those measured outcomes. It cannot establish the consequences of reduced access for people in the separate guideline-concordant category.

## What to test in an AI deployment

Record a dated recommendation before displaying the payer message. Link each subsequent change to the same patient, prescriber, encounter, refill gap, reason, independent review and patient-defined outcome. Randomise access to additional funded review while keeping usual appeal rights intact. Count both harmful continuation and harmful interruption. Do not equate a prescription shift with a rescue. A uniform system-wide restriction changes the availability of alternative prescribers, so the letter trial alone cannot predict its effect.

[Could a second reviewer catch the error?](ADVICE.md)
