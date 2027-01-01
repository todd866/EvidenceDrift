# What did paying practices to look for depression change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FQOFLEEDS.md). Please use public evidence only.

In Leeds, the records changed most at the point the incentive targeted. Across 20 choices of comparison period, the ratio of later to earlier case-finding counts was at least four times larger in the targeted group than in the comparison group. The corresponding ratios for depression codes and first prescriptions were below 1.4. The records cannot tell us how much suffering the programme relieved.

## How the incentive touched the record

In April 2006 the UK's Quality and Outcomes Framework (QOF) incentivised two-question depression case finding in diabetes and coronary heart disease. [McLintock et al.](https://doi.org/10.1136/bmjopen-2014-005178) used monthly data from 65 of 112 Leeds practices. Patients with hypertension, epilepsy, COPD or asthma outside the target group supplied a comparison.

Coding a depression diagnosis could also trigger further assessment requirements. In a [separate interview study](https://www.bmj.com/content/338/bmj.b663), some GPs described using alternative labels to avoid these requirements. A [national time series](https://pubmed.ncbi.nlm.nih.gov/25881283/) also found a shift toward nonqualifying codes. Neither establishes the motives of any Leeds practice. The Leeds investigators anticipated this problem and included low mood and depressed mood. Their diagnosis outcome therefore includes symptoms.

## A check across time windows

Using [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4139660/#BMJOPEN2014005178TB2), divide the mean annual count after the change by the mean before it in each group, then divide the targeted ratio by the comparator ratio. Years refer to financial years beginning in April. The baseline below is 2004–05 through 2005–06.

| Period | Case finding | Depression-related codes | First antidepressant prescriptions |
|---|---:|---:|---:|
| Launch year 2006–07 | 31.65 | 2.22 | 1.42 |
| Following five years | 8.85 | 1.33 | 1.23 |
| Last three years | 6.87 | 1.31 | 1.24 |

The authors separated the launch year because first recording among patients already on registers produced a spike. We varied the baseline start from 2002 through 2005, ending in March 2006, and the later start from 2007 through 2011, ending in March 2012. In these 20 overlapping windows the ratios span 4.01–10.95, 1.22–1.38 and 1.19–1.26 respectively. The ordering of the last two need not hold.

The windows test sensitivity to timing. They do not give independent replications or a causal effect. Register growth, prior trends and spillover all matter. Even before the case-finding incentive, the corresponding case-finding ratio was 1.87 comparing the two full years before and after the broader QOF launch in 2004. These summaries do not reproduce the practice-level interrupted time series.

## A rate that needs its denominator

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4139660/#BMJOPEN2014005178TB3) labels its values annual rates per 100,000 patients. Its 2011–12 targeted diagnosis entry is 0.1093. Table 2 gives 435 diagnoses. Using the reported 2012 target register of 37,229 gives a crude **1,168 per 100,000**. Reading the table as a crude annual rate would require about 398 million patients. A monthly percentage would be closer in scale, but we could not verify the time unit, scaling or weighting and have not silently corrected it.

Ratios cancel any common multiplicative unit conversion. Repeating the 20 windows with Table 3 gives ranges of 3.07–8.99, 1.28–1.59 and 1.21–1.30. Case finding still moves most. This check does not validate the units.

## The patient pathway remains unidentified

Suppose each 2011–12 count represents distinct people within its category on the same 37,229-person register. There were 2,830 recorded case-finding events, 435 depression-related codes and 1,306 first prescriptions. [Lean 4.34.1](QofLeeds.lean) proves that **every integer from zero through 435** is compatible with those totals for the number experiencing all three. The assumption is deliberately generous. Even observing all three would not establish their sequence, indication or benefit.

An AI trained to predict these codes could learn how practices respond to incentives. To audit benefit, link the dated screen and its result to the clinician's assessment, prior treatment, subsequent decisions and patient outcomes, including people who screen negative. The investigators explicitly lacked recovery and treatment appropriateness data. [PROMDEP](PROMDEP.md) illustrates what a separate randomised monitoring study adds and what remains unresolved.

[Recalculation](qofleeds.py) uses the pinned article XML and published aggregates only.
