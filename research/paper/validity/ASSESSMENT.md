# What survives the move from a trial to a clinical decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FASSESSMENT.md). Please use public evidence only.

**A result can reproduce and still answer the wrong question for the patient.** In a sertraline trial, changing a symptom cutoff moved the estimated treatment advantage by only 1.8 percentage points. It also changed the remission label on 151 of 525 scores, assuming both analyses used the same records. In a surgical trial all 150 procedures succeeded at the visit. Only 119 ended with an intact implant removed without extra tools. Those distinctions matter to a clinician deciding whether a patient has recovered and a service deciding what equipment to supply.

Our strongest evidence concerns the consequences of specific choices about measurement and retrieval. The studies do not support a percentage of medical science that is valid, an estimate of intentional wrongdoing, or a general ranking of clinicians and AI. An overall score would mix several different denominators and conceal which claims actually failed.

**The consequence for AI delegation is observable.** In a masked stroke study, Gemini ranked risk within both randomised groups but made exactly the same treatment choice for all 3,950 participants. In a [psychiatric trial](PSYCHIATRY.md), two questionnaires disagreed about remission in at least 46 people at six weeks even under conservative assumptions. It matters whether a model is being judged on predicting a measured outcome, choosing an action or recognising recovery.

## Where the evidence comes from

| Sample | Selection | Inference it supports |
|---|---|---|
| 50,792 records, including 29,005 treatment trials | [ClinicalTrials.gov snapshot](FRAME.md) of completed, randomised interventional trials with primary completion in 2018–22 | Recorded dates and posting proportions in one registry |
| 1,000 treatment trials | [Hash ranking](check_frame.py), 200 per year, before article assessment | Weighted estimates of what specified retrieval procedures find in the 29,005 |
| 264 postings and 382 linked abstracts from 268 trials | [Posted fields](POSTED_PLAN.md) and [strict forward links](ENDPOINT_PLAN.md) within the 1,000 | Conditional numerical checks and machine classification, with overlap between sources |
| Trial datasets, meta-analysis workbooks and selected reports | Availability, clinical interest, prespecified checks within smaller frames and follow-up of anomalies | Reproduction or failure of a particular claim, conditional on the version and analysis |
| Outcome-masked stroke presentations and selected case reports | Trial eligibility and balanced matching for prognosis, retrospective report selection for departures | Performance within the test, with no direct clinician comparison |

The sample is strongest for registered treatment trials. The [six condition groups](DOMAINS.md) can overlap. The registry omits unregistered studies and the frame omits incomplete and terminated trials. There are no comparable probability samples of routine practice, diagnosis, epidemiology, surgery or basic research here. Some investigations use the same trials repeatedly. A new calculation on a trial does not create an independent replication. Dates and complete plans are in the linked studies. Exploratory extensions include the disagreement investigations, the antidepressant comparisons and the sponsor analysis.

## 1. What reaches the reader?

Requiring numerical confidence limits in a structured primary comparison retained 77 of 1,000 sampled trials. The year-weighted yield was 7.69% (approximate 95% interval 6.07–9.31%). Yet 257 postings contained numerical results for two groups. Recovering an interval from those values may require information about clustering, adjustment, repeated measures or crossover. A clinician can reasonably ask for uncertainty even when a database gives the software no field for it.

An independent route through indexed articles produced 79 trials with a Gemini label of an exact first-endpoint match. Only 22 were in both sets. Combining the routes gave a weighted yield of 13.39% (11.32–15.47%). [Source checks](ENDPOINTS.md) found that a comparison of recruitment at two sites passed the numerical screen. A further [search in the reverse direction](RECOVERY.md) recovered trials missed by registry references. The remaining records cannot be called unpublished or devoid of evidence.

Industry led 27.1% of treatment registrations, 50.9% of postings and an estimated 76.3% of records retained by requiring a comparative interval. Combining the interval and abstract routes reduced the last share to 55.2% (47.0–63.5%). The [posting gap](SELECTION.md) persisted within comparable phase, year, size, registration timing, intervention model and masking cells, with substantial variation by phase. Jurisdiction, reporting rules, resources and other factors remain plausible explanations. This is a selection effect on representation. The data do not tell us which treatment effects it biases or in which direction.

A [separate four-drug comparison](COVERAGE.md) offers an example where coverage did affect the estimate. Holding FDA effects fixed and retaining trials with journal counterparts raised pooled Hedges' g from 0.243 to 0.273. The journal pool gave 0.292. Restricting both sources to the same twelve trial identifiers gave 0.316 and 0.319 under broad dose definitions. In one drug programme, phase and coverage coincided. It would be unsafe to use this example to assign a universal correction to journal results.

## 2. What can we reproduce?

| Check | What reproduced | Where the check stopped |
|---|---|---|
| [Structured results](POSTED.md) | All 187 comparative intervals contained their estimates. Among 14 reconstructible Fisher-labelled analyses, nine matched two-sided calculations and four matched one tail. | One headache-prevention result matched Pearson's test instead. Neither test demonstrated a difference. Four further Fisher entries lacked a suitable reconstruction. |
| [Threshold decisions](DUALITY.md) | In 122 of 123 classifiable analyses, interval exclusion and the p-value threshold agreed. | A tic-severity entry gave opposite answers. One agreement control, knee pain, gave p = 0.97 from the paper's means against 0.69 printed. Different registry means reproduced 0.69. |
| [Interview reliability](SSRI.md) | Six subgroup or alternative-definition kappas and the association with feeling worse reproduced. | The overall binary table gives 0.738. No table with those margins can round to the reported 0.84. This does not recover a withdrawal diagnosis. |
| [Stroke trial](RESULTS.md) and [antidepressant effects](COVERAGE.md) | Main unadjusted stroke contrasts and four published meta-analytic estimates reproduced from released data. | Authenticity of individual observations, extraction from original patient charts and all adjusted models were outside those checks. |

These are different tests on partly overlapping results. In particular, 122/123 is a measure of consistency between two threshold decisions among entries with the required fields. It cannot estimate the reliability of an arbitrary medical claim. A wrong label can leave the decision unchanged, and two fields can agree while both refer to the wrong visit. Published discrepancies can arise from rounding, a transcription error or different analysis populations. The knee calculation explicitly tested ordinary rounding. The tic calculation leaves unresolved which crossover model was used.

## 3. What does the outcome represent?

* [Depression](REMISSION.md). At week 12 in PANDA, at least 113 of 529 attendees met one questionnaire's remission threshold while missing the other, assuming the reported visit counts cover all responses. If the only ceiling is total enrolment, the minimum becomes zero. The trial also found an advantage in self-rated improvement. Feeling better since the previous visit and meeting a symptom threshold describe different aspects of recovery.
* [Stopping long-term antidepressants](SSRI.md). ANTLER recorded a 17.6-point excess in relapse after assignment to discontinue (approximate 95% interval 8.7–26.1) and more withdrawal symptoms. With the maintenance count fixed, at least 43 of 135 discontinuation events would need removal to erase the observed excess. No estimate of that number follows from repeat interview agreement.
* [Intracerebral haemorrhage](RICH.md). In the larger trial, an imaging analysis favoured the intervention by 2.04 mL (1.45–2.62), with exclusions after assignment. The functional independence estimate was RR 0.97 (0.87–1.08). A change on a scan gave no demonstrated functional benefit. The interval still permits benefit or harm.
* [Implant removal](BACKUP.md). Trial success with backup, intact removal with the device alone and safety have different denominators and definitions. Under the stated binomial assumptions, including breakage prevents a specified class of exact tests from establishing the proposed safety margin. Breakage alone does not imply clinical injury.

The measurement problem is concrete. Consider the 150 procedures. A record containing only successful removal is constant. No function of that record alone can distinguish the 22 procedures in which operators used additional tools. Recording one more field resolves that particular question. It still cannot tell us which patients would have experienced failure without backup.

## 4. What changes the choice?

For a decision between two actions at a fixed time, let risk under action a among people with observed state x be r(a,x). Predicting high risk under both actions gives no reason by itself to switch. The action depends on the sign of r(1,x) − r(0,x), the harms considered and the patient's priorities. For a fixed binary loss and no information cost, the [Lean calculation](RESPONSE.md) shows exactly when a finer split strictly improves a choice between two treatments. Both subgroups must prefer different actions strictly. Better prognosis alone need not improve treatment.

The [randomised escalation example](ESCALATION.md) illustrates a positive result. Among 76 early nonresponders to behavioural treatment, adding medication improved 24-week weight loss by 3.1 percentage points (1.1–5.1). Mean systolic pressure increased more with medication. Early responders were not randomised to the same choice. These data support an effect on weight in the studied subgroup but cannot establish that this cutoff optimally selects patients or determines their net benefit.

We specifically sought cases where departure from guidance worked. Among 135 selected reports, two earlier readers agreed on improvement in 122. A stricter screen identified eight potentially contrary actions and four followed by improvement. Review of every flagged decision found mismatches involving co-intervention, rescue, explicit exceptions or the outcome being attributed to a different decision. A second reading of archived text recovered all four joint labels and no additional ones among 215 eligible reports. Reproducible labels did not establish comparative benefit. A [heart failure search](HEART_FAILURE.md) yielded no eligible matched pairs after 403 reports were screened. These failures limit what we can claim. They cannot show that beneficial departures are rare.

## 5. What can be delegated to AI?

The masked stroke test gave Gemini 19 baseline variables. Among 1,653 treated presentations with known outcome after an eligibility correction, its AUC for death or dependence was 0.803 versus 0.807 for fitted regression. Among 193 closely matched pairs its concordance was 58.0% (51.3–64.8%). Its difference from regression was −0.5 percentage points (−7.3 to +6.2). The two designs answer different questions. We cannot infer that matching destroyed a measurable amount of information or that the models are equivalent.

Every one of the 22 proposed changes in the original 1,712 presentations added a second antiplatelet agent. This intervention fell outside the trial's comparison. A forecast about illness severity therefore could not score that proposed action. The allocation study then restricted the options to the historical randomised assignments. For all 3,950 presentations Gemini predicted lower risk with aspirin. Predicted benefits varied from 0.06 to 1.90 percentage points, with no ties. Within-arm AUCs were 0.799 and 0.807. The uniform and model policies were identical. No subgroup was available to test whether the model could identify a beneficial departure. That identity says nothing about the optimal treatment of each person. A design calculation shows that small improvements can escape detection when a rule changes few decisions.

Repeatability depended on which action we checked. Replaying all 15 prompts containing a recommendation to change treatment reproduced 148 of 180 actions but only seven of the 22 changes. Replacing the neighbouring cases yielded eleven changes. Five survived both readings. We selected the batches for containing changes. This does not estimate general reliability or show that a particular context caused a change.

An earlier communication experiment graded 47 of 60 unprompted answers to very-low-certainty questions as expressing uncertainty. The strongest claim that AI generally drops documented doubt failed in that sample. The original grader was an AI. No test here estimates what doctors would notice at the bedside or whether use of an AI changes clinical outcomes.

## Which outcome does the warning concern?

In a [blinded regrade of 240 answers](WARNINGS.md), two graders agreed on 232 warnings or omissions. For very-low-certainty questions, asking about confidence increased warnings from 47/60 to 57/60. For high-certainty questions they rose from 14/60 to 24/60 under the second grader. A prompt can increase caution without improving the observed separation of these grades. One answer led with fewer hypoglycaemic events when the question specified serious episodes, for which the interval spanned substantial benefit and harm. A grading system can miss such a change even when its scores reproduce well.

## When two questionnaires disagree

The [psychiatry audit](PSYCHIATRY.md) separates classification from treatment contrast. At six weeks at least 46 of 653 PANDA participants met one self-reported remission rule while failing another, even under the most favourable overlap of missing assessments. Both crude remission contrasts favoured sertraline by less than six percentage points. In the Swedish ECT cohort 41/45 people reporting worsening memory attributed harm to ECT, yet 33/87 reporting improved memory also attributed harm. Present difficulty, remembered losses and attribution need distinct measurements.

In [three stroke recovery trials](STROKE_MOOD.md), fluoxetine reduced recorded depression and increased fractures without a clear gain in disability. The published event counts determine which arm had fewer people with depression or fracture regardless of overlap. Adding injurious falls leaves both orderings possible even if the overlap between fractures and falls is fixed at plausible illustrative values. This is a concrete case where a summary suffices for one decision and fails for a related one.

## Who else is affected?

The [psychiatric regulatory comparison](REGULATION.md) found that symptom and functional measures can lead to different interpretations. It cannot estimate a class advantage in approvals. [Extending the decision to public safety](SYSTEM_ETHICS.md) separates treatment effects from the effect of compulsion. A restriction can expand other people's practical freedom or protect the patient, while imposing a burden that admission counts omit. The two US randomised outpatient comparisons excluded people with a history of violence, limiting inference precisely where the public-safety argument is most salient.

The [conversational feedback study](AI_FEEDBACK.md) separates source attribution, behavioural experiments, clinical outcomes and political predictions. Gemini corrected the scripted claims in every condition when a verified record was available. That result does not establish how a person updates a private belief over many sessions or how often clinical harm occurs. A sample large enough to measure common behavioural errors can be far too small to detect a change in rare first episodes.

## Practical implication

For each automated recommendation, preserve the original source version, the patient's eligibility, the point of decision, the options actually compared, the outcome definition and time, missing observations, adverse effects, rescue resources and evidence for stopping. If a proposed action never occurred under the studied comparison, label its benefit unresolved. If the proposed outcome changes, preserve both measurements and reassess the decision. These are testable safeguards suggested by the failures above. Their effectiveness in practice still needs evaluation.

The findings establish specific instances where compression discards information needed for another question. They do not establish that every decision needs a high-dimensional input, that a clinician necessarily has the missing information, or that adding more variables automatically helps. The relevant test is whether information available before the choice changes the expected ranking of feasible actions under patient-relevant outcomes.

[Study index and source notes](RESULTS.md) · Verification and scope
