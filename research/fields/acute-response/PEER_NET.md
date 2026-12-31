# Who disappears when the analysis requires a questionnaire?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_NET.md). Please use public evidence only.

The [CORE economic evaluation, Tables 4–5](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2023.1031159/full) is a useful example of researchers exposing a problem with their own evidence. Service costs came from records. Health utility required questionnaires. Requiring both for the paired bootstrap retained 223 of 441 people. The remaining 218 account for approximately **85% of intervention-arm acute spending and 66% of control-arm acute spending**, multiplying each printed mean by its group size.

| Utility records | Programme n | Control n | Programme acute + community | Control acute + community | Difference |
|---|---:|---:|---:|---:|---:|
| Complete |107|116|£3,010|£4,801|−£1,791|
| Incomplete |114|104|£8,928|£8,617|+£311|

These are descriptive 12-month costs. Completion follows allocation and may depend on illness and treatment. These rows cannot identify whom to treat. Earlier costs already differ. We cannot infer why anyone did not respond.

Adding the reported £537 mean delivery cost uniformly gives −£1,254 and +£848. With a common fraction missing in both arms, the contrast crosses zero at 59.66% missing. Using the overall 218/441 fraction gives −£215. Retaining the actual, different fractions in each arm gives **−£5**. This is arithmetic sensitivity, without baseline adjustment or participant-specific delivery costs. Table 2 totals differ by −£19. The paper discusses adjustment, so the £14 gap is not an established error.

At £20,000 per quality-adjusted life year, the paired bootstrap gives 96% probability of cost-effectiveness, the original analysis 65%, and the generalised linear model 57%. The authors warn against the complete-case result. These methods vary together, so the 39-point spread cannot be attributed entirely to missingness. Breaking even on cost is a different question from cost-effectiveness.

## What survives in the clinical result?

[CORE Table 2 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6083437/) give 64/218 versus 83/216 returning to any acute service within a year. This includes crisis teams, crisis houses and acute day care as well as wards. The crude net reduction is 9.07 percentage points. Assigning every possible binary outcome to the seven missing people leaves 7.41–10.59 points. That range covers missingness alone, not sampling uncertainty. Total acute days had an incidence rate ratio of 1.01 (95% CI 0.76–1.36).

Even treating those two observed risks as exact population risks, the fraction whose return was prevented could be 9.07–38.43%, with 0–29.36% returning only under intervention. The two fractions move together. [Lean](PeerNet.lean) constructs every feasible joint table on a common integer grid. These are logical possibilities, not inferred adverse events. A return can also reflect appropriate access to care.

Unlike the [mean-score examples](PEER_TRACE.md), there is a defined event here. [Cochrane §15.5.3.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15) describes model-based conversion. With equal-variance normal distributions shifted by half a standard deviation, moving the response threshold from the control mean to two standard deviations above it changes the implied gain from 19.15 to 4.41 points. The earlier papers do not specify such a model in the passages examined.

[Recalculation](peer_net.py) uses aggregate inputs only. A decision system should retain the record-based cost totals even for people missing surveys and show separate results under competing assumptions about their quality of life.

[When does a missing interview change the funding case?](PEER_UTILITY.md)

[Did fewer acute returns mean fewer hospital admissions?](PEER_WARD.md)
