# Better functioning in workers, or better functioning at work?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVIVREWORK.md). Please use public evidence only.

The [journal's VIVRE clinical summary](https://www.psychiatrist.com/jcp/vortioxetine-versus-desvenlafaxine-patients-major-depressive-disorder-partial-response-ssri-therapy-results-vivre-study/clinical-summary/) recommends considering vortioxetine after partial SSRI response when functional recovery matters. It encourages discussion of work performance on the strength of the overall functioning score in employed patients. The trial also measured occupational functioning directly. **Neither published analysis established superiority on that domain.**

## What did the randomized comparison show?

VIVRE compared vortioxetine with desvenlafaxine over eight weeks. The [registry](https://clinicaltrials.gov/study/NCT04448431) lists depressive symptom change as primary. Secondary measures include the Functioning Assessment Short Test (FAST), its domains and a separate quality-of-life work scale. The primary analysis met its noninferiority criterion. The work question here concerns FAST in the employed subgroup.

The [original report, Supplementary Figure 1](https://www.psychiatrist.com/read-pdf/47173) shows a 2.52-point advantage on the 72-point FAST total (95% CI 0.15 to 4.88, p = .037). The [additional analysis](https://www.cambridge.org/core/journals/cns-spectrums/article/efficacy-of-vortioxetine-versus-desvenlafaxine-in-the-treatment-of-functional-impairment-in-patients-with-major-depressive-disorder-results-from-the-multinational-vivre-study/650C57860117AE37E7B4396B02E187A2) reports percentage change in the same trial. A negative difference below favours vortioxetine.

| FAST measure | Original absolute change, p < .05 | Difference in percentage change (95% CI) | Nominal p | Analysed |
|---|---|---:|---:|---:|
| Total | Yes | −6.6 (−13.0 to −0.2) | .04 | 355 |
| Autonomy | Yes | −21.5 (−35.2 to −7.8) | <.01 | 343 |
| Occupational | No | −7.3 (−16.5 to 2.0) | .12 | 350 |
| Cognitive | No | −7.8 (−15.3 to −0.3) | .04 | 356 |
| Financial | No | −1.1 (−14.2 to 12.1) | .87 | 265 |
| Interpersonal | Yes | −8.1 (−16.8 to 0.7) | .07 | 353 |
| Leisure | No | 1.3 (−8.3 to 10.9) | .79 | 349 |

The overall result survives both analyses. Two of six domains change which side of .05 they fall on. A threshold crossing does not establish a difference between effects. The occupational interval admits a meaningful advantage as well as no difference. The additional paper's significant combined subscore (p = .01) sums autonomy, cognition and interpersonal relationships. It contains zero occupational items.

## Who counts in each comparison?

The [supplementary table](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS1092852924000610/resource/name/S1092852924000610sup002.docx) uses observed cases and drops zero baselines separately for each percentage change. On a 0–3 item, improving one step from 1 to 0 earns a 100% reduction. Improving from 3 to 2 earns 33%. Someone starting at 0 who subsequently deteriorates cannot enter that item's percentage calculation. The authors disclose the exclusions. The aggregate data cannot separate the effects of weighting, missing observations and changing eligibility.

Of 360 employed participants in the additional analysis, 309 contributed to holding a job, 339 to speed, 290 to working in their trained field, 283 to earnings and 336 to workload. From those counts alone, **117 to 283** could have contributed to all five comparisons. The lower bound subtracts the sum of exclusions from the group size, and the upper bound uses the smallest sample in each arm. These are logical limits, not estimates of overlap.

Only earnings crossed .05 among the five (p = .03). This is a clinician rating of difficulty over the prior fortnight. It does not measure money earned. Five of 24 individual items crossed .05. Applying Holm's method separately to the five occupational items or to all 24 leaves no individual result below the family threshold, even allowing for rounding. These are sensitivity checks. Neither changes the trial's primary analysis.

## What should travel forward?

The clinical summary accurately cites the total score and suggests discussing work. The evidence supports an average difference in broader functioning among employed participants. A claim about keeping a job, earning more or saving employers money requires another step. The [Canadian savings model](ATWORCBASE.md) lacks this randomized comparator, and VIVRE lacks the year of payroll observations needed to validate that model.

[Reproduction code](vivrework.py) checks the registry revision and the supplementary file hash, reads all 32 estimates and computes the overlap and multiplicity checks. Original domain significance markers were transcribed from Supplementary Figure 1.
