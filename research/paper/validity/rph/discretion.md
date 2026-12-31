# Where does clinical judgement enter the record?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fdiscretion.md). Please use public evidence only.

A service can teach everyone the same unwritten rule. Perfect agreement across hospitals, or between a registrar and a consultant, would then be compatible with extensive informal learning. A second service could reach the same decisions because everyone follows the same written rule. Comparing hospitals alone cannot separate them.

There is a measurable question one step earlier. **Can we reproduce the decisions if we give the model exactly what was recorded?** In a Dutch trauma study, the same model recommended a higher-level centre **415 times using the ambulance crews' entries and 348 times when researchers coded the cases from the ambulance records**. A further 21 recommendations came from the separate clinical judgement field. Looking only for overrides misses the earlier choice of what counts as an injury.

## One journey through the Dutch study

The [2023 study, Methods and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10074221/) covered 80,738 injured patients before and after implementation. The ambulance team could use the app without transmitting its output. Teams sent 978 results and supplied a linkable identifier for 597. They particularly used the app when uncertain. The following accounting concerns those **597 selected registrations**. The paper used different regional thresholds. The outcome here is an Injury Severity Score (ISS) of at least 16, determined later.

| Stage | Higher-level centre | What changed |
|---|---:|---|
| Model with research coding from EMS records | 348 | Retrospective reconstruction |
| Model with field entries | 415 | Net +67 recommendations |
| App combining field model OR judgement | 436 | 21 more recommendations |
| Actual destination | 253 | 217 higher recommendations went lower, 34 lower recommendations went higher |

The [supplement, eTable 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10074221.1/jamanetwopen-e236805-s001.pdf#page=5) gives an example of what happened upstream. Crews flagged suspected serious pelvic injury 137 times and chart coders 20 times. At face value, between 117 and 157 of the 597 binary entries must disagree. For the two model recommendations the corresponding range is 67–431. For margins a and b among n, the range is |a−b| to min(a+b,2n−a−b), in steps of two. The counts alone cannot connect the pelvic entries to changed destinations. Researchers imputed some predictors and rounded pooled values. Treat exact integer ranges for the recoding as sensitivity calculations if pooled counts were rounded. Different assessment times, missing documentation, interpretation and entry errors could all contribute. Neither coding is a reference standard.

### What did judgement add?

| App advice | Actual higher, severe / total | Actual lower, severe / total |
|---|---:|---:|
| Higher | 51/219 | 9/217 |
| Lower | 0/34 | 0/127 |

Every observed severe case received higher advice. Replaying that advice literally changes 251 routes and adds 183 net higher transports for nine additional severe cases covered. This holds the observed severity labels fixed. It tells us nothing about deaths prevented. Of 537 less severely injured patients, 202 actually went higher, versus 376 on replay.

The app uses an OR rule. Let **k** be the number of severe injuries among the 21 higher recommendations added to the model. The published margins admit **every integer from 0 to 21**. The implied sensitivity of the model alone ranges from 39/60 to 60/60. Even where the model agrees with the clinician, both could be reading the same cues.

Here is a witness for every k. Put all 21 additions among the 219 actually routed higher, k severe and 21−k other. The 415 model recommendations then contain 51−k severe and 147+k other routed higher, plus nine severe and 208 other routed lower. The 161 lower recommendations remain unchanged. Any 170 of the 415 can be assigned agreement with the clinician to reproduce the printed 191 clinician positives. These are constructed aggregate tables. The printed 191/597 gives 32.0%, whereas the paper says 32.5%. The 21 count uses only the 436 and 415 totals and the stated OR rule. An undocumented method for handling missing judgements could alter its interpretation. The printed 127 (5.7%) also conflicts with 127/597 = 21.3%.

**At equal capacity even the direction can change.** Compare the model's 415 recommendations with 415 slots filled uniformly among the 436 high app recommendations. The model covers 60−k severe injuries. The second policy covers 60 × 415/436 = 57.11 in expectation. It does better exactly when k ≥ 3. That is a testable claim with one extra count. Uniform tie-breaking isolates the information in the binary label. It is an analytical benchmark, not a proposed transport policy.

At the **actual 253 slots**, a policy using only high/low app advice and breaking ties uniformly can cover at most 34.82 severe injuries in expectation. The crews routed 51. Selection within high advice is informative in this sample. The gap is against a randomised tie-break expectation, not a ceiling on any one realised draw. The app's continuous risk score, detailed field observations, clinician input, geography and resources could all distinguish cases inside that single category. This comparison cannot attribute the gap to experience or averted harm.

[How different would hidden contexts have to be?](context.md) The observed association can reverse in both of two hidden groups. A sharp lower bound quantifies how different their routing or injury rates must be.

[Exact enumeration](judgement.py) · [Lean range and crossover proof](Learning.lean) · [Separate six-row audit of the reported risk ratios](ratios.md)

### Even the missing count would settle only one question

Keep the clinician and model flags separately. Taking 191 clinician positives literally gives 170 positive on both, 245 on the model alone, 21 on the clinician alone and 161 on neither. Let **x** count severe injuries among the 170 on both. For any k from 0 to 21, x can range from 0 to 60−k. That is 1,111 possible allocations of severe cases across the four categories. We can extend every allocation to a table matching the published destination and severity totals.

Give this two-flag policy an advantage. Let it know the actual severe rate of each category, allocate the 253 higher routes to the highest rates first and break ties uniformly. Would that be enough to match the 51 actual severe transports in expectation? **For every possible k the answer can still go either way.** Already knowing the yield of the clinician's extra recommendations leaves the joint distribution unresolved.

| Constructed examples with k = 3 | Both | Model only | Clinician only | Neither | Best expected yield |
|---|---:|---:|---:|---:|---:|
| Severe counts in example A | 23 | 34 | 3 | 0 | 35.20 |
| Severe counts in example B | 48 | 9 | 3 | 0 | 53.28 |
| Higher destinations in both examples | 90 | 108 | 21 | 34 | 253 routes |

In both examples put all nine severe lower destinations in the both-positive group. This gives exactly 51 severe higher and nine severe lower, and even the model's own sensitivity is identical. When k = 3 the [Lean proof](Learning.lean) shows that the best expectation reaches 51 exactly for x ≤ 7 or x ≥ 45. Those cutoffs refer to hidden counts in this example. They are not clinical thresholds. The full enumeration checks every k and supplies witnesses. Constructed allocations carry no probability weights.

The smallest useful next extract depends on the question. For the first comparison at 415 slots, ask whether at least three of the extra recommendations were severe. For the second comparison, obtaining k and x is sufficient. For the learning mechanism, even a full table of both flags, destination and severity would leave rival explanations. Machine-readable ranges · [Constructive enumeration](observability.py)

## How the choice of summary changes the result

An [earlier Dutch study, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7026224/) reports two adult indications, A for a level I centre and B for level I or II. We hold each region's actual volume of level I transports fixed. Give the rule every advantage by ranking its categories using their realised severe fractions. Select from the highest fraction first and break ties uniformly. Swapping any allocation from a lower to a higher fraction cannot decrease expected coverage.

| Adult cohort | Severe | Level I slots | Severe actually routed I | Best mean using A | Largest possible best mean using A and B |
|---|---:|---:|---:|---:|---:|
| Central Netherlands | 435/4,950 | 1,724 | 341 | 234.51 | 330.70 |
| Brabant | 165/6,859 | 1,882 | 120 | 81.91 | 113.80 |

In the first region the apparent advantage over the best one-flag expectation is 106.49 severe cases. Adding a second flag and allowing the most favourable overlap can reduce it to 10.30. The amount we might be tempted to call expertise depends on how little of the rule we recorded.

The actual joint A/B counts are unavailable. Within each of four severity-by-destination cells of size n, allow both-positive counts from max(0,a+b−n) to min(a,b). Sum those intervals separately by severity, enumerate all resulting joint tables, then maximise expected coverage. This relaxes any further logical constraints among criteria. The most favourable overlap has zero severe cases and 335 or 438 less severe cases positive on both flags. This extreme need never have occurred. A separate calculation minimises the level I versus other severe odds ratio **among patients meeting neither flag**. Even the least favourable integer tables give (60/1006)/(82/2575) = 1.873 and (40/1602)/(36/4243) = 2.943, using cases per noncase. The extrema answer different questions.

The empirical conditional mutual information between destination and severity given A is 0.0391 and 0.0139 bits per arrival. This is the weighted mean of the within-flag log likelihood ratios of the joint distribution to its independent product. It describes the published contingency table. It measures neither clinicians' knowledge in bits nor decision value.

**Input audit.** We inferred 341 and 120 from 78.4% and 72.7%. In Central, 186/277 outside A gives 67.1% against 67.5% in the text. Table 1's level III percentages repeat admission percentages. The actual counts give 38.4% and 11.2%. In Brabant B the printed severe cells sum to 36 while the percentages suggest 35. With 35 and 27 transported to I, the best expectation becomes 113.07 and the minimum odds ratio 2.86. Vital signs were multiply imputed, including 28.8% of adult respiration rates in Brabant. Retrospective imputation used information unavailable at the scene. The arithmetic conditions on printed integer counts and cannot correct these measurement problems.

[Overlap enumeration and information](routing.py) · [Lean inequalities](Discretion.lean)

## Can the same pattern arise without a distinctive school of medicine?

Yes. Write c(x) for a common rule on a complete situation x. One learner copies the supervisor. A second independently uses c. If every supervisor uses c, even observing the full response to **every case** cannot tell these accounts apart. They diverge when we change the teaching example while holding the other information fixed. [Learning.lean](Learning.lean) proves that no decoder of the unchanged policy pair can recover both responses. It works even for a constant rule. The construction rules out universal identification from agreement. It leaves open which mechanism actually operates.

Different designs reach different parts of the question.

* [Ethnography in two English practices](https://www.bmj.com/content/329/7473/1013.abstract) found that clinicians relied on shared, internalised working knowledge. It describes how advice circulates. It supplies no percentage for Perth.
* [A US trauma study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3151488/) combined 56,444 transports with interviews and observation. Provider judgement was the sole recorded criterion in 23% of field activations. In the absence of activation, proximity and patient or family preference accounted for 78% of destination decisions. The two groups have different denominators. Both mechanisms can occur in one system.
* [A study of training assignments, pp 15–16](https://web.stanford.edu/~chand04/papers/learning-on-job.pdf#page=15) found little relationship between prior supervisors' average spending and trainees' subsequent spending patterns. Shared instruction could still shape what everyone does. Spending also collapses very different actions.
* [A 2026 randomised trial](https://pubmed.ncbi.nlm.nih.gov/42008277/) assigned 800 US emergency physicians to a training game or usual education. In actual Medicare claims for older adults with severe injury, 402/819 versus 527/919 were not transferred. The adjusted difference was −7 percentage points (95% CI −13 to −0.8). The difference in 30-day death or readmission was −0.4 points (−5 to +4). Training altered decisions. The mechanism and patient benefit remain open.

### A test for the Perth rotation

Start with the public card's instruction to lower the activation threshold for older patients. A useful audit would sample **consecutive presentations including uncalled patients**. Record what was knowable at each decision, what the team initially suspected, who was available, whether staff actually consulted the rule, what was communicated, the subsequent action and time to help. Distinguish suspicion from the eventual diagnosis. Document capacity, distance and competing calls before crediting a difference to skill. Use approved local governance for any real observations. This audit used published aggregates only.

A complementary experiment can use fictional cases with no change to care. Randomise the order of paired presentations and independently vary (1) chart alone versus the same facts plus temporal handover cues, (2) rule alone versus worked examples with senior reasoning, (3) stated resource constraints. Match teaching time and content, vary one cue per pair, include irrelevant cues and unambiguous controls. Use unseen cases after a delay. Account for repeated clinicians and shared teaching groups. Measure call tier, reason, timing and the workload trade-off separately. Keep an independent assessment of time-critical need blind to the decision. A consensus key alone would reward convergence.

If richer presentation changes performance, the record loses decision-relevant information. If exposure changes later choices on unseen cases, teaching can transmit a policy. If only staffing changes decisions, the same clinical assessment can generate different actions. A null comparison with similar teachers says little. Equivalence would require a prespecified meaningful margin and adequate precision. None of these tests alone estimates patient benefit. That requires a separate policy evaluation with outcomes and resource costs.

Screen and counterexamples · [What a randomised trial can and cannot resolve](resolution.md)
