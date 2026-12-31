# Two reviews, six shared trials, one different birth count

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fbridge.md). Please use public evidence only.

The [Canadian guideline, Figure 4a](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=8) and [Neha et al., Tables 2 and 4](https://obsgyn.sjpublisher.org/index.php/OBGYN/article/download/197/186/514#page=13) share six live-birth trials. Bellver, Greco, Groenewoud, Huang and Liu agree in both arms. In Ho the artificial arm agrees too. The difference is **244 versus 333 births among 952 women starting ovulatory treatment**.

The [Ho trial](https://pubmed.ncbi.nlm.nih.gov/38944045/) allowed artificial preparation after initial cancellation. Neha uses births after one completed transfer. The [earlier reconstruction](horizon.md) explains why 244 may refer to the first attempt. We cannot assign those 89 births individually. Choosing a count requires declaring the time horizon and rescue policy.

## Replaying the two reports

| Trial set and method | Ho 244 | Ho 333 |
|---|---:|---:|
| Canadian, eight trials, odds ratio | 1.152 (0.900–1.475) | 1.231 (1.085–1.397) |
| Neha, nine trials, risk ratio | 1.074 (0.913–1.263) | 1.113 (1.004–1.234) |

These reproduce the two published analyses on the diagonal. The units differ across rows. Within a row the only change is the numerator. The Neha lower limit rounds to 1.00. Omitting six of nine trials individually takes it below one, matching their fragility discussion. Their method used a single reviewer and a targeted collection. Agreement on arithmetic cannot validate coverage.

[Paired replay](bridge.py) varies five studies independently (Madani and Yu from Canada, Mounce, Agha-Hosseini and Wei from Neha) and three method choices. These are risk versus odds ratios, restricted maximum likelihood versus DerSimonian–Laird heterogeneity, and modified Knapp–Hartung versus normal intervals. The odds-ratio moment estimator follows the Canadian Mantel–Haenszel centre. The risk-ratio moment estimator uses inverse variance. All models are random effects. Some combinations deliberately mix clinical populations to test dependence. They do not all address the same clinical question.

| Shared trials retained | Pairs moving from an interval including one to entirely above one when using 333, out of 256 |
|---|---:|
| All six | 254 |
| Without Bellver | 169 |
| Without Greco | 236 |
| Without Groenewoud | 200 |
| Without Huang | 183 |
| Without Liu (COMPETE) | 65 |

Both exceptions with all six use only Mounce and Wei as additional trials, risk ratios and modified Knapp–Hartung intervals. The paired lower limits with 333 are 0.9979 and 0.9984. Removing Ho itself is a negative control. In all 256 pairs the two results are then identical.

Exactly 189 matched specifications cross only when COMPETE is present, 65 cross in both sets and two in neither. [Lean](Bridge.lean) bounds this overlap from marginal counts and derives the exact cells given the joint misses. It does not certify statistical estimation. The switching counts are a property of the chosen grid. They estimate neither error prevalence nor the probability of benefit.

## Citation coverage

The [Europe PMC citation endpoint](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/40561125/citations?format=json&pageSize=1000) returned 21 records. The [snapshot checker](compete_trace.py) freezes their identifiers and reports later additions separately. Eleven had linked PMC full text. All eleven contained a matching reference. Nine had direct paragraph links. Grouped citation ranges can evade this check. Ten had no PMC link, including [two](https://pubmed.ncbi.nlm.nih.gov/42640814/) [meta-analyses](https://pubmed.ncbi.nlm.nih.gov/42275665/) whose extraction rows remain unverified. The [COMPETE correction](https://doi.org/10.1371/journal.pmed.1004856) concerns title typesetting.

Neither the Canadian guideline nor Neha appeared in the 21-record snapshot. Both were located separately. They demonstrate why a citation feed alone cannot supply a complete sampling frame. Neha's Table 5 also gives 4 versus 7 pre-eclampsia events for Bellver, consistent with the [previous audit](members.md). It does not supply an independent replication of the Canadian per-protocol or infant-size discrepancies. Absence of a comparable row is uninformative.

The [journal page](https://obsgyn.sjpublisher.org/index.php/OBGYN/article/view/197) dates Neha to 1 August 2026. The PDF cites an October registry check. [Crossref](https://api.crossref.org/works/10.51168/4jy8v537) gives 1 November and creation on 3 November. We leave first availability unresolved. PDF SHA-256 4368b584adc79abb0a93d50bf50ce133590e05c4d152bad1067ad0ff4c22d9cd. No claim about priority or intent follows.

[Pregnancy overlap](overlap.md) checks the same review’s miscarriage estimates and bounds effects among women who would become pregnant under either assignment.
