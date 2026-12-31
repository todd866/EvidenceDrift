# Nine extra calls, at least 161 different decisions

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Freplay.md). Please use public evidence only.

A [prospective study at 12 German and Swiss centres](https://www.mdpi.com/2077-0383/13/6/1714) recorded 3,754 adult trauma arrivals by emergency services. There were 974 team activations. Replaying the older German criteria on the same cohort produced 983. The net difference is nine. The number of people who change categories is much larger.

## What is being predicted?

| Reference group | Patients | Observed call | Replay call | Net difference |
|---|---:|---:|---:|---:|
| Injury Severity Score (ISS) ≥16 | 261 | 221 | 201 | −20 |
| Retrospective composite, Table 2 | 764 | 490 | 437 | −53 |
| Emergency surgery within composite | 140 | 122 | 110 | −12 |
| ICU admission within composite | 460 | 384 | 316 | −68 |
| Death within 48 h within composite | 38 | 29 | 29 | 0 |

Rows overlap. The composite includes physiology, injury, treatment and outcomes already influenced by care. It is an imperfect proxy for needing a team. Tables 4 and 6 give 40/261 (15.3%) versus 60/261 (23.0%) without a call among severely injured patients. The abstract’s 26.2% corresponds to 983/3,754, the overall replay activation rate. Tables 5 and 7 give 274/764 (35.9%) versus 327/764 (42.8%) without a call under the composite. Among the 140 who underwent emergency surgery, between 12 and 30 observed calls would disappear and between zero and 18 would be gained using those two margins alone. We cannot infer that surgery would be withheld or delayed.

## Reconstructing the missing comparison

The paper does not give paired calls. Within any subgroup the net change is gains minus losses. Total switches are gains **plus** losses. We can add lower bounds across disjoint groups.

1. Inside the composite, ICU admissions lose 68 calls on balance. Other composite cases gain 15. Everyone outside gains 62. This gives at least **145 switches**.
2. Subdivide differently. In ISS ≥16, ICU admissions lose 25 calls on balance (184 to 159), while that entire severity group loses 20. The remaining severe patients must gain at least five. In the composite, calls among people with systolic BP below 90 rise from 51 to 70. Table 4 has zero severe low-BP noncalls, so at least 19 gains are outside ISS ≥16. Outside both sets, calls rise from 475 to 536, another 61 gains. These three disjoint sets require at least 85 gains and hence at least 76 losses. That is **161 switches**.
3. If all recorded high-risk cases qualify in the guideline replay, 48 uncalled high-risk composite cases must gain a call. Since the composite loses 53 net, at least 101 lose a call. Outside it there are at least 62 gains. This gives **211 switches** under the additional coding premise. These bounds are alternatives.

[Lean](Policy.lean) verifies the counting implications. [Integer optimisation](joint.py) permits overlap between ISS and the composite and imposes the categorical counts in Tables 4–7 for sex, low GCS, low BP, four injury locations, surgery, ICU and early death. It checks the resulting integer margins directly. The feasible extremes are 161 and 1,439 switches without the high-risk premise, or 211 and 1,335 with it. These are extrema for that system of constraints. The model leaves unreported relations between features free and does not impose the means, clinical dependencies or a complete patient history. It does not prove clinical plausibility of an extreme or the reason a clinician departed from the rule.

The [2026 national registry evaluation](https://pubmed.ncbi.nlm.nih.gov/42277933/) found improved mortality stratification under revised 2022 criteria in 66,273 people aged ≥60. It addresses a later algorithm and a different question. Neither dataset measures the same switch counts at Perth.

## How a percentage survives a trip into a briefing

In a [37-centre US study of ground-level falls, ages 65–89](https://pubmed.ncbi.nlm.nih.gov/42726697/), the abstract prints **934/39,016** twice, once as the projected full activation fraction for a Glasgow Coma Scale threshold ≤8 and once as undertriage. The [American College of Surgeons briefing](https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/october-13-2026-issue/study-challenges-trauma-activation-protocols-for-older-adults-after-falls/) repeats both uses. The briefing supplies no independent confirmation. This check covers the public abstract and briefing. The full journal tables could resolve the discrepancy.

Assume the overtriage denominator is everyone with a full call, its numerator is those without a high-intensity time-sensitive intervention (HITS), and the undertriage denominator is everyone else. The following reconstruction treats the latter numerator as HITS recipients without a full call.

| Quantity | Observed | GCS replay |
|---|---:|---:|
| Full calls | 2,154 | 811 |
| No full call | 39,583 | 39,016 |
| HITS among full calls | 556 | 494 |
| HITS among other patients | 919 | 934 |
| Full calls / all patients | 2,154/41,737 (5.16%) | 811/39,827 (2.04%) |
| HITS among those without full calls | 2.32% | 2.39% |
| Full calls among HITS recipients | 556/1,475 (37.7%) | 494/1,428 (34.6%) |

The last two rows ask different conditional questions. The apparent 2.4% risk among noncalls says little about how many people who received urgent interventions had a full team. The reconstructed populations also differ by 1,910 patients, including 47 HITS recipients. The reason is unresolved.

**Conditional result.** If the replay is a subset with unchanged HITS labels, at most 47 of the 556 previously covered recipients can be absent. That leaves 509–556 observed calls among the same recipients, against 494 in replay. Even under that generous interpretation, the net loss is **15–62 full calls** among them. No estimate of preventable deaths follows. Other response tiers and actual interventions may still be available. The Perth card uses GCS ≤9 among multiple triggers.

Even holding the overlap population at 1,428 recipients and the old and new call counts at 509 and 494, 25 losses and 10 gains give a paired exact two-sided p of .0167, while 50 losses and 35 gains give .1284. Both are hypothetical integer tables. This illustrates missing pairing information for HITS coverage. It does not reproduce or challenge the reported .52 for the distinct undertriage comparison.

## A service that changed policy in both directions

**Stavanger introduced a reduced response.** In [Tables 5–7 of the first evaluation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3412315/), 166/585 major injuries went without a team before the change. Afterwards, 108 of 183 received a full team, 40 received a reduced team and 35 got neither. For any team, the missed share fell from 28.4% to 19.1%. For a full team, it rose to 41.0%. Both conclusions are arithmetic consequences of the same data. The decisive clinical question is whether the smaller team sufficed for those 40. Severity used NISS >15. The 60-month baseline aligns with the earlier registry reconstruction, so keep it in the same evidence family.

**Stavanger removed the reduced response years later.** In [Tables 3–4 of the second evaluation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9532293/), missed severe cases rose from 18/122 in 2017 to 31/102 in 2018. Here severity used ISS >15, and the registry shrank from 721 to 513 cases. These are different periods, definitions and patients. The two changes do not form a controlled reversal experiment.

| Comparison of 2018 with 2017 | Earlier | Later | Crude odds ratio | Pearson p |
|---|---:|---:|---:|---:|
| Overtriage per activation as printed | 562/665 | 366/436 | 0.958 | .801 |
| Same numerators per registry entry | 562/721 | 366/513 | 0.704 | .008 |
| Undertriage per severe injury | 18/122 | 31/102 | 2.523 | .0048 |
| Same numerators per registry entry | 18/721 | 31/513 | 2.512 | .0017 |
| Correct as printed | 141/721 | 116/513 | 1.202 | .193 |

Table 3 puts OR 0.7 and p = .008 beside the first row’s fractions. Both reproduce on the second row. The paper’s undertriage p = .002 similarly reproduces to three places per registry entry, the comparison shown in Table 4. The direction of the increase in missed severe cases survives. The apparent improvement in overtriage per call does not. The printed correct-triage p = .98 also fails to reproduce from those fractions. Severe cases minus misses plus overtriaged cases imply 666 and 437 calls, one above the printed denominators in each period. We preserve the printed figures. These comparisons use unadjusted Pearson tests without continuity correction. Reproducing a statistic on an alternative denominator does not establish which code the investigators used.

Policy implications · [Arithmetic checks](policy.py) · [Tests](test_policy.py)

[Swedish denominator replay](matrix.md) compares two opposite threshold crossings and tests the internal consistency of the four-hospital TRAUMALERT analysis.
