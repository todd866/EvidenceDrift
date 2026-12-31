# Did grouping different kinds of support change the depression comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNODE_AUDIT.md). Please use public evidence only.

Only one of the [three supportive therapy rows](COURSE_LINKS.md) directly connects different broad treatment classes under our reconstruction. Removing that case-management trial moves the estimated odds ratio for combined treatment versus psychotherapy from 1.17 to 1.29. Both intervals span one. This is a sensitivity experiment. We could not recover the original analysis exactly.

## How much evidence is direct?

The [Dutch module](https://richtlijnendatabase.nl/richtlijn/depressie/combinatiebehandeling_van_psychotherapie_en_farmacotherapie_2024.html) reports eight response comparisons in Table 19.3. Matching each course to [appendix G.2.2, pp. 79–80](https://osf.io/download/gtezd/) gives the number of direct studies and the reported proportion of direct evidence. Each cell compares the row with the column. Discretionary means care after the acute phase was left to practice.

| Combination treatment | Psychotherapy then discretionary | Continued psychotherapy | Medication then discretionary | Continued medication |
|---|---:|---:|---:|---:|
| Continued | 0 (0%) | 5 (73%) | 1 (22%) | 8 (74%) |
| Then discretionary | 8 (58%) | 0 (0%) | 9 (74%) | 1 (12%) |

Four of eight comparisons have at most one direct study. Indirect evidence requires exchangeability of treatment comparisons across studies. These percentages are not the probability that a conclusion is true.

## Rebuilding the network

We extracted 211 arms across 81 study identifiers. We grouped psychotherapy plus usual care or antidepressants as combination, psychotherapy alone as psychotherapy, and usual care alone as standard care. We omitted no-treatment, placebo followed by discretionary care and medication switched to placebo arms without exact counterparts in the nine-node main table. We treated continued family therapy plus medication as continued combination. Within each study we summed arms mapped to the same node. A study with only one remaining node supplies no between-node contrast.

The [online information](https://pubmed.ncbi.nlm.nih.gov/30006262/) and [Brazilian psychotherapy](https://pubmed.ncbi.nlm.nih.gov/25089513/) trials each compare two arms coded as psychotherapy followed by discretionary care. Omitting both leaves our estimates unchanged. In the [case-management trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539297/), the appendix codes the added problem-solving intervention as psychotherapy plus usual care. Its 26/84 responses versus 36/87 in case management therefore enter our combination versus psychotherapy comparison. This trial randomized the addition of problem-solving training. It did not randomize medication exposure.

The initial mapping reproduces 33 of 36 direct study counts. For courses followed by discretionary care, we count seven combination versus psychotherapy studies instead of eight, 22 combination versus standard instead of 21, and one psychotherapy versus standard instead of two. The [review](https://doi.org/10.1002/wps.20906) reports 65 combination and 30 psychotherapy arms followed by discretionary care. We get 67 and 28.

## Which results depend on the mapping?

To close that two-arm gap we enumerated all 1,596 ways to move two of 57 psychotherapy-plus-usual-care arms to psychotherapy. Of these, 384 assignments reproduce all 36 direct study counts. They are mathematical alternatives, not equally plausible clinical classifications.

At the published heterogeneity variance of 0.196, the combination versus psychotherapy odds ratio after discretionary follow-up ranges from **0.94 to 1.35**. Nine estimates fall below one. All 384 approximate 95% intervals include one. Dropping the case-management trial raises the odds ratio by 5.2% to 10.4% relative to each corresponding fit. Eight point estimates cross one. This does not establish a treatment reversal.

Eighteen assignments reproduce the printed 1.08 to two decimals. None simultaneously reproduce that value and both estimates against standard care (1.97 and 1.83). The original arm mapping, treatment exclusions, pooling and variance calculations remain unresolved. This result cannot justify correcting the published estimate or changing a recommendation.

[Python](node_audit.py) takes the pinned OSF PDF and uses Poppler and NumPy. It fits inverse-variance log odds with study intercepts, adding half the shared heterogeneity variance to each arm variance so differences share the appropriate covariance. A zero cell triggers a 0.5 correction within that study. The base estimate is 1.17 (0.79–1.73), or 1.29 (0.85–1.95) after omission. The script also checks variances zero and 0.4. Intervals condition on coding and variance. Two AI readers checked the source labels and direct counts. The alternative fits are our exploratory calculations.
