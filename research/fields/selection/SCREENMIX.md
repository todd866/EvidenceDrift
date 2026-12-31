# What did the eight depression screening studies test?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSCREENMIX.md). Please use public evidence only.

**Removing the entire TRIPPD trial barely changes the pooled depression result. Its parenting-stress result is a different story.** The US review prints 128/322 beside 72% and 117/233 beside 74%. Those fractions give 40% and 50%. Below we trace which numbers reproduce the reported benefit and where they enter the evidence base.

## What got counted as a screening trial?

The [JAMA evidence review](https://jamanetwork.com/journals/jama/fullarticle/2806145) abstract calls the prevalence result eight randomized clinical trials. Its [full report](https://www.ncbi.nlm.nih.gov/books/NBK592805/) supplies enough information to challenge that description. Join Table 8 (design), Table 9 (population totals), Table 11 (care components) and Appendix E Table 3 (outcomes) by trial.

* Table 8 distinguishes five RCTs from three CCTs. Glavin (1,489), Wickberg (618) and van der Zee (3,089) account for 5,196 of 10,244 analysed participants. The narrative acknowledges Glavin's municipal comparison but calls the remainder randomized. The [Dutch investigators](https://pubmed.ncbi.nlm.nih.gov/28882876/) explicitly describe their study as quasi-experimental. The exclusion below uses the report's design codes throughout. CCT alone does not settle the allocation method.
* The five postpartum studies and one pregnancy study supply 9,820 participants (95.86% by headcount, distinct from statistical weight). These overlap the design categories above. Outside those populations, [Whooley](https://pubmed.ncbi.nlm.nih.gov/10840264/) screened both groups and the 206 analysed were follow-up respondents among initially positive older patients. [Williams](https://pubmed.ncbi.nlm.nih.gov/10320115/) compared case finding with usual care. At three months the study reassessed depressed participants and a random sample of others. The 218 analysed cannot simply supply an unweighted population prevalence.
* Across the wider 17-study review, four controls went unscreened (report p. 21). Three of those studies carry RCT codes. Two of the three, Leung and MacArthur, concern postpartum care. An unscreened control still allows differences in support after detection.

## How much does the design label matter?

[Calculation](screenmix.py) using printed odds ratios for diagnosis or above-threshold symptoms, selecting Glavin and Leung at 26 weeks postpartum, Dutch major depression alone as in Figure 4, and Table 9 precision for Whooley. Log standard errors use log(upper/lower)/3.92. REML with Knapp–Hartung 95% intervals, then a sensitivity bounding the residual variance multiplier below by one. This reconstructs both the overall and postpartum estimates to published precision. Using the broader Dutch endpoint instead gives 0.579 (0.474–0.707). Matching rounded estimates does not uniquely identify inputs.

| Restriction | Studies | Analysed | OR (95% CI) | Bounded interval |
|---|---:|---:|---|---|
| All | 8 | 10,244 | 0.600 (0.496–0.727) | 0.496–0.727 |
| RCT codes | 5 | 5,048 | 0.615 (0.504–0.752) | 0.476–0.795 |
| RCT codes and unscreened controls | 3 | 2,183 | 0.533 (0.350–0.812) | 0.282–1.007 |

The programme benefit survives the design restriction. With three studies the interval depends on the variance convention. With only two outside pregnancy and postpartum care the conventional adjustment becomes particularly misleading. Nearly identical odds ratios at 13 and 104 weeks shrink the interval even though each study individually includes unity. They answer different questions.

The [US recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/screening-depression-suicide-risk-adults/) draws on more than prevalence. Table 9 also reports general adult remission in three studies (1,396 participants, OR 1.52, 1.41–1.63). A [Canadian review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9396828/) required comparable downstream management and treatment resources. That criterion isolates the added value of screening more closely. [Canada's adult guidance](https://canadiantaskforce.ca/guidelines/published-guidelines/depression-in-adults-update/) advises against routine questionnaire screening while retaining clinical vigilance. This audit establishes neither a reversal of US guidance nor a complete explanation for the disagreement.

For a decision system, record the population sampled at follow-up, who saw the result, and which services changed. A hospital adding a mandatory score without the care programme cannot assume it bought the pooled effect.

## Why did Canadian reviewers count just one postpartum trial?

The [Canadian review](https://doi.org/10.1186/s13643-022-02022-2) required comparable access to management in both arms to isolate the incremental effect of offering screening. Its [perinatal guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC9328462/) retained the 462-person Hong Kong trial by Leung. Even controls received questions about mood, sleep and other concerns. In contrast, [TRIPPD](../acute-response/TRIPPD.md) also changed the support available for diagnosis and treatment. A commissioning decision to fund a complete programme and a decision to add a questionnaire to existing care call for different trial comparisons.

## Where did the precision come from?

The same calculation reproduces four more Table 9 estimates using Figure 4 (printed p. 125). Here higher odds favour the programme. For remission, the rows inferred from the denominators and effects are Bergus, Wells, Rost, Callahan, Bijl, Morrell, Glavin and Wickberg. These calculations use the review's estimates, retaining any adjustments in them. They cannot verify original cluster corrections.

| Outcome | Analysed | OR (95% CI) | Modified Knapp–Hartung interval |
|---|---:|---|---|
| Combined | 8,448 | 1.63 (1.37–1.95) | 1.37–1.95 |
| Combined, general adults | 1,675 | 1.53 (1.38–1.70) | 1.14–2.05 |
| Remission | 2,302 | 1.58 (1.23–2.02) | 1.23–2.02 |
| Remission, general adults | 1,396 | 1.52 (1.41–1.63) | 0.93–2.49 |

The last row pools Bergus 1.70 (0.56–5.20), Wells 1.51 (1.18–1.93) and Rost 1.51 (0.79–2.90). Close agreement makes the usual Knapp–Hartung multiplier very small. The [modified calculation](https://pubmed.ncbi.nlm.nih.gov/26573817/) checks how strongly the resulting precision depends on that agreement. Both versions use the same estimated effect. The sensitivity is specific to the subgroup.

[Wells](https://pubmed.ncbi.nlm.nih.gov/10634337/) supplies 83.9% of that subgroup's reconstructed inverse-variance weight. All three studies screened both arms per Figure 4. Wells assigned clinics to guidelines by mail or programmes offering staff training and follow-up resources including access to psychotherapy or nurse support. An estimate can be precise about a programme and supply little information about the marginal effect of asking the questions.

## Why did the general adult trial change populations?

The rule on p. 23 and in Table 9 ranks remission first, reversed prevalence second and response third. For [Williams](https://pubmed.ncbi.nlm.nih.gov/10320115/), Appendix E Table 4 lists 32/67 versus 8/30 with at most one symptom among those initially depressed at 13 weeks. Figure 4 uses absence of a depressive disorder at the same visit in the larger sample (97/153 versus 35/65), explicitly marked as reversed prevalence. The remission subtotal also reconstructs without Williams. I found no rationale for this exception in the stated rule. An eligibility clarification could resolve it.

Using the Appendix E remission estimate (2.51, 0.98–6.44) changes general adult remission to 1.56 (1.26–1.93), modified interval 1.09–2.23. Replacing the Williams row in the combined analysis moves 1.63 to 1.67 (1.37–2.04). Adding it to all-population remission moves 1.58 to 1.60 (1.27–2.03). The apparent exception attenuates the estimated benefit. It supplies no evidence of deliberate inflation.

## Are the numbers beside the percentages actual patient counts?

Figure 4 prints n/N (%) on both sides of 16 comparisons. In six of 32 arms the displayed fraction misses the displayed percentage even allowing half a percentage point for any rate ending in .0 and half a tenth otherwise. The [integer checks](Real.lean) include rounding ties.

| Study and arm | Printed fraction | Printed % | Fraction as % | Any numerator possible at that denominator? |
|---|---:|---:|---:|---|
| Bergus intervention | 12/24 | 52 | 50.00 | No |
| Bergus control | 10/27 | 38 | 37.04 | No |
| Wells control | 193/386 | 50.1 | 50.00 | No |
| Jarjoura intervention | 11/33 | 32 | 33.33 | No |
| Jarjoura control | 5/28 | 17 | 17.86 | No |
| Yawn control | 60/178 | 35 | 33.71 | Yes, e.g. 62 |

These are checks of the raw-frequency interpretation. Adjusted estimates need not be achievable as unweighted frequencies. The other 26 arms passing this test does not establish their provenance. The source checks below separate inherited percentages from derived counts.

### Follow the largest contribution back to the trial

[Wells Table 5 and Data Analysis](https://jamanetwork.com/journals/jama/fullarticle/192281) give standardized predictions averaged over the same patients under each treatment assignment. The analysis used weights and multiple imputation. The authors explicitly report omitting cluster adjustment because their estimated intraclass correlations were close to zero. Reproducing that choice independently would require the clinic data.

At six months 49.9% predicted positive in usual care becomes 50.1% predicted negative. Multiplying by 386 gives 193.386. The [review](https://www.ncbi.nlm.nih.gov/books/NBK592805/) prints 193/386 (50.1%). Appendix E Table 4 marks the comparisons as adjusted. For both scales at both visits, multiplying the complementary predictions by the review denominators and rounding recovers all eight numerators. Five percentages are impossible as raw frequencies at the stated denominators.

Using the resulting integers as independent event counts reproduces all four printed odds ratios and all eight confidence limits to two decimals. This is evidence of numerical compatibility with reconstruction. The extraction code and actual raw event counts are unknown.

| Outcome | Review OR (95% CI) | Approximation from trial uncertainty |
|---|---|---|
| CES-D at 26 weeks | 1.46 (1.13–1.88) | 1.46 (1.12–1.90) |
| CES-D at 52 weeks | 1.33 (1.03–1.72) | 1.33 (1.02–1.74) |
| Two-item screen at 26 weeks | 1.51 (1.18–1.93) | 1.50 (1.17–1.92) |
| Two-item screen at 52 weeks | 1.46 (1.14–1.88) | 1.47 (1.12–1.93) |

The [sensitivity calculation](screenmix.py) assumes the printed t tests compare standardized probabilities. It infers the variance of their difference as (difference/t)², recovers covariance using both reported standard errors and applies the delta method to the logit difference. Rounded source numbers limit precision. Substituting only the selected 26-week two-item estimate moves general adult remission from 1.52 to 1.51 (1.40–1.63), and overall remission from 1.58 to 1.57 (1.22–2.02). This makes little practical difference here. The adjusted predictions should still travel with their provenance, especially if a downstream system tries to reconstruct individual patient outcomes.

### How far back do the other discrepancies go?

**Bergus.** The [2009 evidence tables](https://www.ncbi.nlm.nih.gov/books/NBK36399/) already give 52% and 38% at 24 weeks. Multiplying by the later review's 24 and 27 and rounding yields 12 and 10. Those integers reproduce the later OR 1.70 (0.56–5.20) using a log Wald interval. The original denominators behind the percentages remain unverified.

**Jarjoura.** The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC1494675/) describes the ten-point BDI decline across six and twelve months. Figure 4 places it at 52 weeks. A change averaged across visits can include temporary improvement that has disappeared by the last visit. The 32% and 17% multiplied by randomized arm sizes 33 and 28 round to 11 and 5, reproducing 2.30 (0.69–7.70). The publication does not establish that these reconstructed integers represent responders at the last visit alone. Raw counts and the extraction procedure remain uncertain.

**Yawn.** [TRIPPD Figure 2 and Tables 4–5](https://www.annfammed.org/content/annalsfm/10/4/320.full-text.pdf#page=7) distinguish primary analysis totals (178 usual care, 219 intervention) from 12-month questionnaires returned (173, 235). Table 4 reports 60 (35%) and 98 (45%). The first percentage works with 173, the second with 219. The review's 60/178 cannot yield 35%. The trial used mixed models. Its adjusted OR 1.74 differs from the crude 1.59 obtained from the review counts. No count substitution is warranted.

The [trial table](https://pmc.ncbi.nlm.nih.gov/articles/PMC3392291/) also splits intervention responders by marital status. If these are ordinary percentages rounded to whole points, 44 (50%) requires 88 participants and 54 (29%) requires at least 184. Together that requires at least 272, while 98 (45%) permits at most 220. Even allowing missing marital status cannot fit 272 within 220. A transcription error or a different basis for the percentages could explain this. For the usual-care arm, intersecting admissible denominators across five complete responder splits and the total leaves 171–173 under a common-denominator assumption. This does not uniquely identify 173.

### What happens if we discard TRIPPD alone?

The US combined outcome takes one estimate per study, mixing remission, reversed prevalence and response. Yawn contributes a five-point PHQ-9 improvement. Neither the eight-study prevalence estimate nor the reconstructed eight-study remission estimate uses that response. Removing the whole study avoids guessing a corrected denominator or substituting a crude effect for an adjusted one.

| Combined outcome | With TRIPPD | Without TRIPPD |
|---|---|---|
| All populations | 16 studies, 8,448 people, OR 1.63 (1.37–1.95) | 15 studies, 8,051 people, OR 1.64 (1.33–2.02) |
| Postpartum | 6 studies, 6,013 people, OR 1.98 (1.60–2.43) | 5 studies, 5,616 people, OR 2.03 (1.56–2.65) |

These are reconstructions from rounded study estimates using the method above. A stable average across programmes leaves the contribution of the questionnaire unresolved.

### Does the overall result depend on these three studies?

Removing Bergus, Jarjoura and Yawn together as a sensitivity check leaves 13 comparisons (7,939 analysed), combined OR 1.63 (1.28–2.08). This excludes studies with unresolved reporting issues regardless of effect direction. It leaves Wells in place because the original describes standardization. It does not fix any underlying sampling bias.

General adult remission then relies on Wells and Rost. Both printed ORs equal 1.51. With these rounded inputs the residual dispersion vanishes and the unmodified Knapp–Hartung calculation returns 1.51–1.51, although the individual intervals span 1.18–1.93 and 0.79–2.90. The modified interval spans 0.34–6.71. This is a stress test of the estimator, not an interval the reviewers published. Treating identical rounded point estimates as exact agreement gives a spurious impression of certainty.

## Did the programme reduce parenting stress?

[TRIPPD Table 3, p. 325](https://www.annfammed.org/content/annalsfm/10/4/320.full-text.pdf#page=6) reports elevated parenting stress at 12 months among women initially scoring at least 10 on the EPDS. The table headers give 322 intervention and 233 usual-care women. Footnote b ties this endpoint to returned questionnaires. The row gives 128 (72%) versus 117 (74%), p = .82. The authors reported no relationship between the intervention and changes in parenting stress. This is a secondary outcome distinct from the PHQ-9 response in Table 4.

Both the [August 2022 review, p. 408](https://www.uspreventiveservicestaskforce.org/uspstf/document/draft-evidence-review/screening-depression-suicide-risk-adults) and [June 2023 review, p. 420](https://www.ncbi.nlm.nih.gov/books/NBK592805/) carry the following combination into Appendix E Table 10.

| Calculation | Intervention | Usual care | Crude odds ratio |
|---|---:|---:|---:|
| Review fractions, evaluated | 128/322 = 39.75% | 117/233 = 50.21% | 0.654 (95% CI 0.465–0.919) |
| Denominators consistent with the trial percentages | 128/177–179 | 117/158–159 | 0.880–0.938 across six possibilities |

The review prints 72% and 74% beside the first pair of fractions and retains p = .82. The fractions reproduce the reported OR 0.65 and CI 0.47–0.92 using an independent log-Wald calculation (nominal p = .0145). This is what happens arithmetically when everyone outside the response denominator is counted as free of elevated stress. A lower questionnaire completion fraction in the intervention group then favours intervention even if stress prevalence among respondents differs little. The calculation does not establish what the reviewers intended.

[Enumerating the denominators](parentstress.py) assumes ordinary whole-percent rounding with either tie direction. Each possible crude respondent interval includes one. The six lower limits range from 0.543 to 0.579 and upper limits from 1.424 to 1.519. None is a replacement for a practice-cluster analysis. The published p-value need not equal a simple unadjusted test. We have neither respondent-level linkage nor evidence identifying the exact denominators. Weighted percentages could also violate the rounding assumption.

[Lean](Real.lean) verifies the conditional denominator and odds bounds. It also proves that assigning every missing outcome in both arms elevated stress reverses the full-cohort risk ordering compared with assigning none. Those extremes demonstrate nonidentification. They are not prevalence estimates.

A less extreme sensitivity check assigns the same hypothetical risk of elevated stress to people without measurements in both arms. For 178 intervention and 158 control respondents, the two full-cohort risks coincide when (128 + 144r)/322 = (117 + 75r)/233, or r = 83.49%. Across the six possible denominator pairs the crossover ranges from 78.84% to 85.61%. Above the crossover the direction reverses. This calculation cannot tell us how likely any missingness pattern was.

Two adjacent checks help distinguish calculation from evidence. The partner-satisfaction row also reproduces from header totals, 2/322 versus 6/233, OR 0.24 (0.05–1.18), while the trial prints 2% and 5%. The suicide mortality estimate 0.73 (0.01–36.91) reproduces by adding half an event and half a non-event to each arm with zero observed deaths. Its direction follows from unequal group sizes alone.

This discrepancy changes nominal significance in the family outcome table. It does not enter the depression response pool in Figure 4. We found no use of this parenting-stress estimate to change the recommendation.

## Which way did parenting distress move in PoNDER?

The [trial methods](https://njl-admin.nihr.ac.uk/document/download/2001743#page=56) describe a Parenting Stress Index (PSI) short form with three additive components. In this trial the scale runs from 1 for strong agreement to 5 for strong disagreement. [Table 23](https://njl-admin.nihr.ac.uk/document/download/2001743#page=81) and [Table 40](https://njl-admin.nihr.ac.uk/document/download/2001743#page=96) explicitly identify higher PSI scores as favourable. This orientation should travel with the trial. It cannot be inferred from the words “parenting distress” alone.

Appendix E Table 9 of both the [August 2022](https://www.uspreventiveservicestaskforce.org/uspstf/document/draft-evidence-review/screening-depression-suicide-risk-adults) and [June 2023](https://www.ncbi.nlm.nih.gov/books/NBK592805/) evidence reports labels higher parenting distress scores “Worse” while coding higher PSI totals and both other components “Better”. The means are unchanged. Following that label would reverse two six-month findings.

| Population | Intervention vs control | Adjusted difference and 95% CI | Trial interpretation |
|---|---|---|---|
| All with subscale data | 47.4 vs 46.3 | +1.2 (0.4 to 2.0) | Favours intervention |
| EPDS ≥12 at six weeks | 41.3 vs 38.1 | +3.5 (1.3 to 5.8) | Favours intervention |

These groups overlap. They are not independent replications. The review's narrative generally describes postpartum benefits. The error applies to the table label. No downstream reversal has been demonstrated.

### A separate test using only summary statistics

Among at-risk controls the review reports a total-score SD of 50.4, versus 20.4 in trial Table 23. The reported component sample sizes and SDs are (114, 9.5), (118, 6.9) and (113, 7.7). For 106 people with all components, each component's centred sum of squares cannot increase when restricting to the subset and re-centring. By the triangle inequality the total sample SD is at most

    (√113 × 9.55 + √117 × 6.95 + √112 × 7.75) / √105 = 25.248 (rounded).

This allows half a last decimal place on every component, arbitrary correlation, and different component denominators. It assumes ordinary sample SDs and complete total scores formed from the same component records. Different imputation or weighting could break the bound. The direct disagreement with the trial is independent of that assumption.

[Python](ponder.py) checks the eight pairs of source summaries, both review versions, and all four total-score bounds. [Lean](Real.lean) proves the pointwise three-component inequality for integers and the arithmetic contradiction conditional on the summed bound. The weaker bound from that inequality is 25.459 rounded upward. The sample linkage and extraction are empirical assumptions.

Using 50.4 instead of 20.4 reduces the descriptive standardized mean difference from 0.511 to 0.288 for the same 211 intervention and 106 control responses. This illustration uses ordinary pooled SDs. It does not replace the cluster analysis. The review's total-score rows also display the trial's unadjusted differences (9.2 and 2.1) in rows marked adjusted. The adjusted point estimates in the trial are 9.3 and 2.3. The at-risk adjusted interval in the technical report has a malformed lower limit, so it is not used here.
