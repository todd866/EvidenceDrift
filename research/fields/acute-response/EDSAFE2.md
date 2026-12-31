# Did emergency care prevent crises or change which ones appeared in the record?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEDSAFE2.md). Please use public evidence only.

[ED-SAFE 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10193260/) tested a package of changes to emergency care at eight US sites, including quality improvement and collaborative safety planning. This was not a direct test of removing risk categories. The [registry](https://clinicaltrials.gov/study/NCT02453243) describes a broad six-month composite. It includes death and acute care for suicidal thoughts or behaviour. That endpoint can capture service demand. It cannot count crises for which nobody sought care.

## Reconstruct the published comparison

[Table 2](https://doi.org/10.1001/jamapsychiatry.2023.1304) uses index encounters with a positive screen and discharge from the emergency department. People could contribute again outside the six-month exclusion window.

| Outcome | Baseline, 1,030 | Implementation, 967 | Maintenance, 764 |
|---|---:|---:|---:|
| Composite | 216 (20.97%) | 213 (22.03%) | 117 (15.31%) |
| ED visit for ideation alone |163|155|89|
| ED visit related to an attempt |52|54|25|
| Death, broader coding |2|4|3|
| Death, narrower coding |1|2|1|

* The discussion describes a five-point absolute fall from baseline to implementation. The printed rates **rose 1.06 percentage points**. The Results report no significant difference for that pair. The declining trend within implementation answers a different question.
* Maintenance versus baseline fell **5.66 points**, or 26.97% relative. The discussion gives a number needed to treat of 25. The reciprocal of the crude difference is 17.68, rounded up to 18. A value of 25 would require four points. An alternative calculation may exist, but the passage gives no inputs that recover it. Neither reciprocal establishes a causal effect per person.
* The [design report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7484364/) describes pairing higher and lower screening sites and randomising the start dates of the pairs. The main paper's limitations deny cluster randomisation despite its Methods describing random timing. Every site moved through the same sequence. Comparing all baseline encounters with all maintenance encounters does not itself control calendar time.

## What survives changing the endpoint?

The ideation-only visit rate fell 4.18 points, accounting arithmetically for 73.8% of the composite decline. Attempt-related visits fell 1.78 points. The residual contribution was −0.30 points. The visit rows sum to the visit union. Deaths can overlap with visits. Do not add the death counts as if the categories were disjoint.

Even allowing arbitrary overlap, the crude rate of an attempt-related ED visit or broadly coded death fell by 1.38 to 1.97 points. If the visit union and broad deaths exhaust the composite, only one baseline death overlaps a visit and no maintenance death does. The corresponding counts are 53 or 54 versus 28. Exploratory two-sided Fisher tests give p = .167 or .137. These checks ignore site, time and repeated encounters. They cannot replace the trial analysis or demonstrate equivalence. The authors acknowledge insufficient power for deaths or attempts.

The direction for that narrower outcome survives. Its magnitude and evidential precision differ from the composite. Holding baseline ascertainment fixed, 44 additional maintenance encounters with previously unobserved composite events would erase the crude improvement. This is a tipping point, not evidence that any were missed.

## What reached readers?

The [NIMH account](https://www.nimh.nih.gov/news/science-updates/2023/emergency-department-intervention-reduces-adult-suicide-risk) describes roughly 30% lower likelihood of ideation, attempt or behaviour. That magnitude approximates the relative composite change. The wording drops the requirement that nonfatal events come to clinical attention. [AHRQ's results section](https://psnet.ahrq.gov/innovation/suicide-prevention-emergency-department-population-ed-safe) retains the visit and hospitalisation definition. The adjusted odds reduction of 43% in the paper is distinct from the crude relative risk reduction.

A service could reduce recorded returns by preventing crises, providing effective alternatives or making it harder to seek help. Independent follow-up should ask about crises, unmet needs and care outside the index system. Report all screen-positive presentations and changes in discharge decisions, then compare contemporaneous sites by assigned rollout date. A programme that changes who is detected or discharged can also change who enters the analysis. The package comparison cannot identify the effect of safety planning alone.

[Recalculation](edsafe2.py) · [Lean checks](EDSafe2.lean) · [From alerts to care](ALERT_PATH.md)
