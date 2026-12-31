# What did the prediction buy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSTRATIFIED.md). Please use public evidence only.

[A systematic review](https://doi.org/10.1038/s41380-022-01528-4) searched through September 2020. Of 308 psychiatric models developed, 62 had validation in an independent sample. The reviewers found implementation studies for one model. This is a historical snapshot with unequal follow-up time. Early work can be useful before implementation.

In the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9156409.1/41380_2022_1528_MOESM1_ESM.docx) the development and bias rows align by position and study reference. Overall 291 were rated high risk, 12 unclear and five low. Among the 27 labelled predictive, 25 were high and two unclear. Seven had an entry in the external column, all high risk. An entry can describe only features. Risk of bias does not establish actual error.

Reference 92 reports depression and anxiety models with split-sample AUCs of 0.64 and 0.70. The [later cluster trial](https://doi.org/10.1001/jamapsychiatry.2021.3539) cites this work as reference 12. The trial evaluated a care pathway including training and allocation guidance. The development ratings do not rate the trial.

## A rival explanation the authors raised

Table 2 shows reliable and clinically significant PHQ-9 improvement in 264/505 versus 134/297, a raw 7.16 percentage point gain. The reported adjusted odds ratio was 1.40 (95% CI 1.04–1.87). High-intensity therapy reached 332/583 versus 107/368. Mean sessions rose from 5.84 to 7.10. Could increased access alone account for the raw depression contrast?

Let u and v be high-intensity shares in the two depression subsets. Under a common low-intensity response probability b and constant absolute benefit d, the expected response rates are b + ud and b + vd. The two margins permit 254–332 and 36–107 high-intensity recipients respectively in those subsets. For every one of the 5,688 count pairs allowed by these margins, solving both equations gives valid probabilities. Required benefits range from 13.35 to 50.17 percentage points. With 288 and 86 recipients, response probabilities of 37.73% and 63.24% reproduce both rates in expectation with no variation in benefit between patients.

This is a compatibility calculation using four margins only. It does not estimate the effect of intensity, assess its plausibility, reconstruct individual observations or reproduce cluster-adjusted inference. The trial provides evidence for the package. To isolate allocation value, randomise services to model-guided versus clinician allocation with the same therapy capacity, training and safety exceptions. Track waiting times, deterioration, functioning and displacement of other patients.

Table 2 also appears to mix denominators for prior low-intensity care. The printed 13.9% matches 46/332, while 7.6% matches 28/368. Among high-intensity recipients the latter would be 28/107 or 26.2%. This does not affect the calculation above.

Source checks in stratified.py use the supplement as pred.docx and [trial XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC8655665.1/PMC8655665.1.xml) as strat.xml. Both inputs are hash checked.

## Did the expected patients benefit most?

The trial hypothesized gains through better outcomes for complex patients. Table 2 reports 63/160 versus 22/65 in complex cases (+5.53 points) and 201/345 versus 112/232 in standard cases (+9.99). Applying both sets of rates to the pooled mix gives +8.73 points. The raw ordering goes against a larger gain in complex patients. This does not establish a subgroup interaction. The comparison is descriptive and ignores clustering and sampling error.

Allow baseline improvement to differ by complexity, holding the effect d of intensive care constant. For each stratum j, let g be its observed outcome gap, n and m its intervention and control sizes and x its expected control high-intensity count. Expected intervention high-intensity count is n*g/d + n*x/m. Across strata the sum cannot exceed 332. At least 36 control recipients must be in the depression subset. Placing all 36 in the standard stratum minimises the sum because 345/232 < 160/65. The smallest compatible d is then 15.55 points.

The endpoint would imply only 57 complex intervention patients receiving intensive therapy. If all complex patients were recommended intensive therapy and agreement implies receipt, at most 60 disagreements (583 minus 523) allow a minimum of 100 complex recipients. Substituting x_complex >= 65*(100/160 - g_complex/d) increases the minimum d to 16.66 points. The script checks both boundaries with fractional expected counts. These are sensitivity calculations conditional on selected margins and exact fits to observed rates. They are neither confidence limits nor estimates of treatment benefit. A 30-point example fits both strata with less extreme allocations. Plausibility requires independent evidence.

## Follow the funding

The [NIHR-funded StratCare-2 protocol](https://njl-admin.nihr.ac.uk/document/download/2048628) explicitly hypothesises better distribution of therapy. It compares algorithm-supported joint decisions with usual stepped care, with longer follow-up and economic evaluation. This directly addresses a service purchase decision. The two arms do not require equal shares of intensive therapy. A positive result alone would therefore still leave open whether clinicians given comparable access could do as well. This is a design distinction, not evidence about investigators' motives.

## How large is 16.66 points in other trials?

[Mohr et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6916718/) randomised 312 people with depression. Immediate telephone CBT used 10.16 therapist hours versus 5.26 for supported internet CBT with escalation. Early completion for remission occurred in 56/155 and 56/157. The risk difference was +0.46 percentage points (Newcombe 95% interval −10.08 to +11.00). This secondary event uses randomised denominators. The primary symptom analysis included 270 people with follow-up. Satisfaction favoured immediate telephone CBT among respondents, 62.3 versus 57.4.

Suppose entering telephone CBT had the same constant 16.66-point benefit regardless of timing, all assigned to immediate telephone CBT entered it, and this was the only pathway effect. With 36/157 escalating, the implied policy gap is 12.84 points, above the observed upper limit. This is a tension under strong assumptions. The escalation fraction is observed and uncertain. The calculation treats it as fixed. The US trial required PHQ-9 below five for two weeks for early remission, compared with a final score below ten and a drop of at least six in StratCare. The treatment mix and populations differ. No cross-trial hypothesis test is warranted.

[Cuijpers et al., Table 1](https://research.vu.nl/ws/files/104504994/jamapsychiatry_cuijpers_2019_oi_190013.pdf#page=6) pooled four direct individual versus guided self-help CBT comparisons. In units favouring individual therapy the standardised symptom advantage was 0.12 (95% interval −0.31 to 0.54). For equal-variance normal distributions separated by d, the largest difference across single cutoffs lies at the midpoint, 2Φ(d/2) − 1 for positive d. At 0.12 this gives 4.78 points. Reaching 16.66 requires at least 0.421 SD, within the published interval. A change-plus-threshold outcome need not follow this model. These comparisons weaken confidence in a large universal intensity benefit while leaving both matching and other mechanisms open.

dosecheck.py checks the [archived trial XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC6916718.1/PMC6916718.1.xml). The meta-analysis contrast is manually transcribed. These are selected external benchmarks, not a systematic review.
