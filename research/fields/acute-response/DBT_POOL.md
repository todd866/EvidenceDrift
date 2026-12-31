# Which adolescents should be offered DBT-A?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDBT_POOL.md). Please use public evidence only.

[NICE recommendation 1.11.4](https://www.nice.org.uk/guidance/ng225/chapter/Recommendations#interventions-for-self-harm) says to consider dialectical behaviour therapy adapted for adolescents for young people with significant emotional dysregulation and frequent self-harm. [Evidence review J, p. 34](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=34) explains the decision. The committee judged broad provision poor value and drew on clinical expertise to identify a group it expected could benefit. The pooled estimate does not test that selection rule.

## What entered the economic model?

[Figure 7 and model inputs, pp. 84–89](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=84) combine four comparisons and apply the relative risk to a UK six-month baseline of 14.2% for repeat self-harm requiring hospital attendance. These are participants with events over participants analysed.

|Comparator|DBT-A|Control|Weight|
|---|---:|---:|---:|
|Usual care|2/13|1/15|1.6%|
|Enhanced usual care|3/14|8/14|7.0%|
|Enhanced usual care, Norway|3/39|7/38|5.2%|
|Supportive psychotherapy, US|33/72|41/65|86.3%|

Inverse-variance pooling on log risk ratios at the reported zero between-study variance gives **0.69 (95% CI 0.51–0.92)**. At the assumed baseline that implies 44 fewer people per 1,000. Restricting to the two enhanced-care rows gives 0.39 (0.17–0.90), or 86 fewer. Omitting only the US row gives 0.48 (0.22–1.06). These sensitivity checks retain zero between-study variance. The comparator subgroup test (p = 0.23) establishes neither a difference nor equivalence.

The [US trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC6584278/) compared two active therapies and assessed self-harm by interview. Its six-month binary counts complement the reported event-free counts. They do not require a hospital visit. Using that contrast to estimate UK hospital presentations assumes the relative effect travels across different care, ascertainment and populations.

Even setting those differences aside, the same US data give two answers. Holding the crude risk ratio (0.727) fixed gives a treated risk of 10.32% at 14.2% baseline. Holding the crude odds ratio (0.495) fixed gives 7.58%. Both reproduce the observed US risks exactly. That is **39 versus 66 fewer per 1,000**. Neither is an observed UK effect. The binary odds ratio differs from the trial's ordinal model estimate.

Of 86 and 87 randomised, 14 and 22 respectively lack this binary endpoint. With all randomised participants in the denominators, the crude advantage disappears exactly when the missing DBT-A group contributes at least eight more events than the missing comparison group. This bounds the extracted row only. It does not estimate missing outcomes or reproduce the trial's longitudinal analysis.

## What gets lost when outcomes are combined?

The [Swedish SBU synthesis, Figure 4.2](https://www.sbu.se/contentassets/a7cc694aeba640068123211242ce165c/bilaga-5-metaanalyser.pdf#page=30) identifies the Norwegian 3/39 and 7/38 as emergency visits or admissions for self-harm at treatment end. In the subsequent year the [Norwegian follow-up, Figure 1 and Table 2](https://www.med.uio.no/klinmed/forskning/prosjekter/dialektisk-atferdsterapi-ungdom-selvskading-oppfolging/publikasjoner/mehlum-et-al-dbt-a-jaacap-2016-%281%29.pdf) reports mean episode counts of 5.5 versus 14.8 (38 versus 37 participants), yet emergency visits in 22.2% versus 12.1% (8/36 versus 4/33 in SBU). The latter risk ratio is 1.83 (0.61–5.53). Admissions are tabulated separately. The table alone does not establish the reason for every visit.

The two point estimates move in opposite directions. Frequency, the probability of any episode and use of emergency care can diverge. These aggregates cannot establish individual trajectories or an increase in emergency use caused by therapy. The later row is outside Figure 7.

## Does the targeting rule hold up?

A [secondary US trial analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6849475/) found that baseline emotional dysregulation moderated the contrast for total self-harm. That is evidence for one part of the rationale within a selected population.

A later [individual participant data synthesis](https://pubmed.ncbi.nlm.nih.gov/39892472/) found a stronger relative benefit among people with multiple previous episodes during months 6–12 (interaction odds ratio 0.33, 95% CI 0.12–0.94, nine studies, 1,771 participants). This compares effects across subgroups across therapies. It is not the treatment odds ratio for DBT-A. For repetition within 12 months the adjusted DBT-specific individual-data row in [Table 4](https://eprints.gla.ac.uk/347196/1/347196.pdf) contains one study of 28 participants (1.31, 0.15–11.26), a different window with little precision.

Neither result shows how much is gained by selecting on both features together. A direct check would compare DBT-A with the locally available alternative across the four combinations of baseline features, retaining episode counts, emergency presentations and functioning separately. To assess actual uptake, link eligibility to offers, starts and outcomes, including people never referred. A guideline records what was advised. It cannot tell us who received care.

[Calculation](dbt_pool.py) · [Lean checks of the missing-event threshold and transport inequality](DBTPool.lean) · [Economic model audit](SHIFT_COST.md) · [UK endpoint](SHIFT460.md)
