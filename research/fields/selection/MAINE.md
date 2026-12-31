# How much clinical discretion survives a payer rule?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FMAINE.md). Please use public evidence only.

Maine Medicaid imposed prior authorisation on selected psychiatric drugs in July 2003. A clinician could document medical necessity with supporting notes or use the preferred-treatment route. The restriction on second-generation antipsychotics ended after eight months. Anticonvulsant restrictions continued. This was an administrative intervention before modern clinical AI.

## Follow the patient through the rule

* [Starts](https://pubmed.ncbi.nlm.nih.gov/19956079/). Among 5,336 continuously enrolled Maine and 1,376 New Hampshire patients with bipolar illness, the interrupted series estimated a 32.3% relative shortfall in treatment initiation against expected rates four months into the policy. The authors estimated roughly 50 fewer starts per 10,000 patients per month. They saw no clear compensating rise in preferred starts or change in established users switching (RR 1.03, 95% CI 0.76–1.39). Actual prescribing and requests were unavailable. This is a relative change in a flow, not a third of patients losing treatment.
* [Gaps](https://pmc.ncbi.nlm.nih.gov/articles/PMC6498839/). The study uses the same continuous cohort sizes for spending. It compares 1,960 Maine and 266 New Hampshire initiators for discontinuation, defined using a gap of at least 30 days in drug coverage. The relative hazard ratio comparing changes across states was 0.97 in the first 30 days and 2.28 thereafter. Conditioning on initiation selects a group the policy itself could change. Claims cannot establish whether a particular gap was clinically justified.
* [Subsequent care](https://pmc.ncbi.nlm.nih.gov/articles/PMC3053119/). The 1,014 historical and 946 policy initiators again total 1,960 Maine patients. The analysis explicitly dropped New Hampshire because outpatient trends were not comparable. Table 2 contrasts after discontinuation with on-treatment periods across cohorts. Among people outside community mental health centres it estimated 0.16 additional emergency visits per patient-month (95% CI 0.05–0.26). Among centre attenders psychiatric visits decreased by 0.64 (CI −1.26 to −0.03). No detectable hospitalisation effect. These subgroup associations cannot be multiplied by all enrollees to estimate harm or cost.

These papers examine one policy with overlapping populations. They cannot serve as three independent replications.

## What the abstracts lose

The gaps paper's abstract gives 1.36–4.33 for 2.28. Its results and discussion give 1.15–4.52. The subsequent-care paper repeats the abstract interval in its introduction. A [later review](https://ajmc.s3.amazonaws.com/_media/_pdf/AJMC_06_2016_Rajagopalan%20%28final%29.pdf#page=11) gives the body interval in its table. The latter has geometric midpoint 2.280 versus 2.427 for the former. This supports the body interval under a log-symmetric Wald assumption. Both exclude one. The underlying fit is unavailable.

The authors report $27 per patient over eight months and $144,072 across 5,336 patients. That multiplication checks. The text describes $3.40 both as a trend change and as monthly savings. A constant monthly gap gives $27.20. A pure slope change starting at zero gives $95.20 or $122.40 depending on month origin. These are unit checks, not corrected estimates. Recovering cumulative savings requires fitted counterfactual levels, slopes and their timing. Net savings additionally require administrative and downstream costs.

## What to record before introducing automation

[Another Medicaid programme](https://pubmed.ncbi.nlm.nih.gov/35139293/) recorded 264,901 inpatient and 53,687 outpatient mental health service requests in 2017–18. Medical necessity denials were 1.5% and 0.4%, respectively. Different services, places and years preclude direct comparison. The denominator starts after a request reaches the payer.

[Lean](Real.lean) proves that even if intended starts n and fills f are known, any number from zero through n−f can be formal refusals in a nested one-request model. The construction permits intended starts to disappear before filing. It excludes resubmission and alternative routes. It does not estimate any refusal count.

Capture intended care before showing the coverage rule, clinical reasons for revision, attempts, exceptions, decisions, review delays, substitutions, actual access and patient-reported consequences. Link by episode and retain the option to decline. Compare a funded independent appeal service with usual access using a staggered rollout, preserving existing rights and immediate escalation. Measure outcomes across all eligible episodes including never-filed cases. Neither an override nor a refusal establishes which decision was appropriate.

[Arithmetic and archived text checks](maine.py) use PMC6498839, PMC6524522 and PMC3053119 version 1 XML.

[Did other prescribers offset a randomised Medicare warning?](LETTERS.md)
