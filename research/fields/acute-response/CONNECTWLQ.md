# Does a better cognitive test score mean better performance at work?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCONNECTWLQ.md). Please use public evidence only.

The CONNECT trial found an eight-week benefit of vortioxetine over placebo on its primary cognitive test. The estimated difference in percentage productivity loss at work was −1.35 points (95% CI −3.08 to +0.39). A reader subtracting the arm means in the original table gets **−7.48**. Both routes use the same paper.

## Which result should a reader extract?

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4839526/) gives adjusted changes and separately reports each contrast against placebo. The [2016 erratum](https://doi.org/10.1038/npp.2016.181) changes two placebo cells. The original [PDF, page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC4839526.1/PMC4839526.1.pdf#page=7) and archived XML retain the errors. The XML links to the correction in its metadata.

| Work Limitations Questionnaire outcome | Drug | Original subtraction | Corrected subtraction | Published contrast | Nominal p |
|---|---|---:|---:|---:|---:|
| Productivity loss | Vortioxetine | −7.48 | −1.34 | −1.35 | .127 |
| Productivity loss | Duloxetine | −6.87 | −0.73 | −0.73 | .398 |
| Time management | Vortioxetine | −17.83 | −8.12 | −8.13 | .045 |
| Time management | Duloxetine | −12.23 | −2.52 | −2.53 | .528 |

Each corrected subtraction agrees with its reported contrast within rounding. Use the model contrasts and their uncertainty. The correction leaves them intact. A system ingesting only arm means would exaggerate both drugs' apparent benefits. This is a reproducible extraction failure mode. I found no evidence that a review actually pooled those erroneous numbers.

## What passed the trial's own test?

The paper specifies three ordered tests against placebo. The [posted registry results](https://clinicaltrials.gov/study/NCT01564862?tab=results) give p = .019 for digit symbol substitution, .001 for perceived attention and planning, and .017 for clinician-rated global improvement. All three pass in sequence. Neither the outcome list nor the 15 result measures in the registry version submitted 4 February 2015 names the Work Limitations Questionnaire. That absence cannot tell us what the original analysis plan contained.

The work questionnaire covered an employed subset. The paper reports the inconclusive productivity result and highlights time management. Its methods describe four work subscales plus productivity loss. Treating those five vortioxetine comparisons as one family gives a Bonferroni-adjusted p of .225 for time management. This sensitivity analysis leaves the three ordered tests alone. It cannot rule out a real work benefit.

## What travelled into later papers?

A [cognitive meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5091829/) describes the numerical productivity changes and singles out time management. The [AtWoRC introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6676443/) also cites time management. These mentions share one trial. A Europe PMC search for CITES:25687662_MED AND (WLQ OR "work limitations") returned eight records. I screened the five with PMC identifiers, including PMC10816732, PMC10508062 and PMC5932468. This limited search cannot establish how frequently the result was reused.

AtWoRC supplies a different test. In that Canadian open-label study, change in self-reported cognitive difficulties correlated with change in self-reported productivity loss at week 12 (partial r = .634, Table 2). Change on the performance test had a weaker association (partial r = −.172, Table 4). Higher test scores indicate improvement, while higher difficulty scores indicate worse symptoms. The analyses adjust for different baseline cognitive measures. Shared reporting could strengthen the first association. The authors discuss the weak second association explicitly.

For a patient asking about work, these studies leave two separate uncertainties. CONNECT cannot establish the size or even direction of the productivity effect with confidence. AtWoRC cannot establish how much of the change would have happened without treatment.

[Reproduction code](connectwlq.py) checks the archived article hashes, correction link, four contrasts, registry and correlation tables. The two replacement means were transcribed from the erratum. The registry is live and the script checks its revision date. No participant records are needed.
