# What did the patient and clinician know beyond the risk category?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FJUDGE483.md). Please use public evidence only.

Among episodes the Manchester Self-Harm Rule put in a single positive category, higher and lower clinician ratings separated observed six-month repeat rates by **at least 25.77 percentage points**. The patient's own rating separated them by **at least 20.54 points**. These are in-sample bounds rounded to two decimals. The paper gives enough information to establish them without knowing which individuals received which combination of ratings.

## What was measured

[Table 1 of the five-hospital study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5451643/) records 483 episodes from 464 people. The outcome was hospital-treated repeat self-harm within six months. Of 145 episodes followed by a repeat and 338 without a recorded repeat, the counts above each prespecified threshold were as follows.

| Higher group | Repeat | No recorded repeat |
|---|---:|---:|
| Manchester score ≥1 |141|271|
| ReACT score ≥1 |140|259|
| Clinician rating ≥6/10 |107|121|
| Patient rating ≥6/10 |101|125|

Liaison nurses conducted 374 of the assessments. Both judgments were answers to a single question. A [later analysis](https://pubmed.ncbi.nlm.nih.gov/33261707/) uses the same cohort and reproduces the two global rating counts. It supplies no independent replication. A [published critique](https://pmc.ncbi.nlm.nih.gov/articles/PMC5734608/) challenges broad claims of superiority. Here the question is narrower. What distinctions survive inside a fixed binary category?

## A result that does not require the missing cross-tabulation

Only four of the 145 repeats were Manchester-negative. At least 103 of the 107 clinician-positive repeats must therefore be Manchester-positive. At most 121 non-repeats can be positive on both. So within Manchester-positive episodes, the clinician-positive repeat rate is at least 103/224 (46.0%). The clinician-negative rate is at most 38/188 (20.2%). Both extremes fit at once.

[Python](judge483.py) enumerates every pair of overlap counts separately for each comparison. [Lean](Judge483.lean) checks the Manchester inequalities conditional on the overlap bounds.

| Binary category held fixed | Additional rating | Possible observed difference in points |
|---|---|---:|
| Manchester positive | Clinician | +25.77 to +52.91 |
| Manchester positive | Patient | +20.54 to +47.71 |
| ReACT positive | Clinician | +24.15 to +58.61 |
| ReACT positive | Patient | +18.72 to +53.23 |

The ranges reflect missing pairings, not sampling uncertainty. Both additional ratings may draw on the same history or conversation. The raw items or total score may already encode some of this information. This comparison cannot isolate tacit expertise, establish out-of-sample accuracy or measure who would benefit from treatment. Clinical actions after assessment could themselves change the outcome.

**Can the patient add something the clinician missed?** Anywhere from zero to all 38 clinician-negative repeats could have been patient-positive. Among clinician-negative non-repeats the corresponding count is 4 to 125. Reporting the joint counts by outcome would resolve that question at these thresholds without releasing records. To test experience itself, record predictions before and after discussion, retain the underlying item responses and test at new sites.

## Why reasonable people can disagree over which rule wins

For illustration, count a false positive as one unit and a missed repeat as w units. Manchester incurs 271 + 4w, ReACT 259 + 5w, clinician 121 + 38w, patient 125 + 44w. At equal costs the clinician wins among those four. At w = 5 ReACT wins. At w = 15 Manchester wins. At w = 20 flagging every episode costs less than any of the four. This simplified loss ignores whether intervention works, burdens patients or displaces other care. It is a diagnostic of a hidden value judgment, not a triage policy.

## How evidence entered practice

The [2022 NICE evidence review G, pp. 12–14](https://www.nice.org.uk/guidance/ng225/evidence/g-risk-assessment-and-formulation-pdf-11196377252#page=12) lists the prediction study under Other. Two different studies were listed under effectiveness. The committee found no evidence of tool effectiveness for its question and explicitly relied on experience for much of the guidance. It worried that labels could deny people care. It also discussed the gap in machine-learning research and prioritised other research questions because it expected little change to practice.

[NICE NG225 section 1.6](https://www.nice.org.uk/guidance/ng225/chapter/Recommendations#risk-assessment-tools-and-scales) advises against using risk categories for prediction, access to care or discharge. The [2024 safety investigation](https://www.hssib.org.uk/patient-safety-investigations/mental-health-inpatient-settings/interim-report/) then found that some electronic records required those categories. Staff described fear of blame and investigators described how reviews of deaths still asked about the labels. Some services removed automated prediction and made room for narrative and family views.

A required field does not prove it determined care. These observations establish a conflict in the work system, without estimating national prevalence or patient harm. The next audit should compare what happened when the field became optional. Check access to care, follow-up and patient experience alongside documentation, accounting for concurrent staffing or service changes. [Related evidence on prompts and care](ALERT_PATH.md).
