# Can random recommendations look successful in a breast cancer AI benchmark?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGBAGREE.md). Please use public evidence only.

**24,091 of 50,000 random recommendation lists produced a survival difference favouring agreement at nominal P < 0.05.** Each list recommended hormonal treatment to 572 of 686 people, matching the 83.4% rate in [BITES, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9235492/). No recommendation used patient information. The actual BITES result was much more extreme. Only 45 of these lists did at least as well by the published criterion.

The distinction is between two questions. Do patients who happened to receive the recommended treatment have different outcomes from those who did not? Would using the rule to choose treatment improve outcomes over a specified alternative? The first comparison mixes the effect of treatment, selection into treatment and the ability to choose who benefits.

## A fixed-cohort negative control

We kept the recorded treatment, recurrence-free survival time and event indicator together. We sampled the indicated number of positive recommendations uniformly without replacement for each list. Agreement meant receiving the suggested treatment, including no hormonal therapy when none was suggested. We compared agreement and disagreement by the two-sided log-rank test, following the [published analysis code](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/bites/analyse/analyse_utils.py#L266-L275) for binary recommendations without ties.

| Positive recommendations | P < 0.05 either direction | P < 0.05 favouring agreement | P < 0.05 either direction within treatment strata |
|---|---:|---:|---:|
| 343 of 686, balanced | 2,452 | 1,228 | 2,515 |
| 520 of 686, ITES rate | 14,498 | 14,498 | 2,520 |
| 572 of 686, BITES rate | 24,091 | 24,091 | 2,503 |

Each row uses 50,000 draws. In the last column we summed the two treatment-specific log-rank scores and variances before standardising. This removes the between-treatment difference for this diagnostic check. It does not estimate a policy effect. The percentages describe repeated recommendations on one fixed cohort. They are not estimates of a clinical false-positive rate.

## Why the rate matters

With 572 positive recommendations, a treated patient has an 83.4% chance of matching. An untreated patient has only a 16.6% chance. This sorts patients by treatment even though the list knows nothing about them. Recommending treatment to everyone simply compares treated with untreated. We obtain P = 0.003427, matching the reported 0.0034 for both always-treat rules.

For an event time with n at risk, a treated, d events and b treated events, the treated log-rank contribution is b − da/n. If the recommendation rate is q, the expected number of agreements at risk is qa + (1−q)(n−a). The same formula applies to events. Substitution gives

**E[agreement score] = (2q − 1) × treated score.**

[Lean 4.37.1](GBAgree.lean) checks the risk-set algebra and summation after clearing denominators. The expectation uses equal recommendation probability for each person conditional on the fixed data. The identity applies to the raw score. Variance, standardised scores and P values do not scale this way.

## What remains of the AI result?

At the printed BITES threshold of 0.000016, 45/50,000 random lists favoured agreement as strongly or more. At the ITES threshold of 0.000198, 227/50,000 did so at that model's rate. Frequency alone seldom produced results that extreme. A rule using baseline prognosis or treatment propensity also differs from random recommendations. These tail counts cannot separate those explanations from treatment-effect heterogeneity and do not adjust for model selection.

The [trial report](https://pubmed.ncbi.nlm.nih.gov/7931478/) records 473 randomised patients. The [prognostic analysis](https://pubmed.ncbi.nlm.nih.gov/10206288/) describes 686 with 299 events. BITES explicitly describes about 65% randomised assignments in its test set. A [later prediction paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11323082/) describes all 686 as randomised. The public files used here contain treatment but no assignment-mechanism flag. A comparison restricted to verified randomised assignments would require that information and the allocation probabilities.

The [checker](gbagree.py) verifies identical multisets of the 686 treatment, time and event triples in two public distributions, including 246 treated patients. The [BITES data instructions](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/examples/data/RGBSG/README.md) identify the R data as an alternative source. We checked the always-treat benchmark and cross-checked sampled log-rank statistics against SciPy. We did not retrain BITES, inspect its individual predictions or establish byte identity with its test file. No patient records are distributed here.
