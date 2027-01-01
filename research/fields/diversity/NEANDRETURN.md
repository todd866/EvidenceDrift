# How precisely can we date early gene flow into Neanderthals?

> **Working reanalysis · open for review.** AI-assisted audit of published simulation summaries. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Early%20gene%20flow). Per-replicate model choices and rejection counts would resolve the remaining ranges.

[Could one encounter have reached both Neanderthal lineages?](CONTACTMAP.md)

[Would two encounters look like 20,000 years of contact?](NEANDSPAN.md)

**People could have left a genetic record in Neanderthals even if few of their descendants joined the later expansion across Eurasia.** This makes early contact an important part of the Out of Africa reconstruction. The evidence for another episode of contact is stronger than the evidence for its exact date and size.

[Li and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12885488/) compared histories with one or two episodes of gene flow from modern humans into Neanderthals. Their simulation comparison starts with 5% at 200,000 years ago. A later contribution of 0.5% fits best at 100,000 years ago for Vindija and 120,000 for Chagyrskaya. These are times assigned to ancestral lineages. The fossil findspots in Croatia and Siberia do not locate the encounters.

## How often did the method get both answers right?

The authors used approximate Bayesian computation. They simulated genomes under different histories and compared ten summaries of genetic sharing with the observations. They also treated simulated data as observations to see how often the method recovered a known history.

We combined [supplementary tables S8–S10](https://pmc-oa-opendata.s3.amazonaws.com/PMC12885488.1/NIHMS2126551-supplement-Supplementary_Material_Figures_Tables.pdf#page=43). At the two settings that led the real-data comparisons, the simulations give the following results. Each row describes a simulated history, not an individual fossil.

| Simulated second contribution | Detect at BF ≥ 5 | Correct date | Correct fraction | Both correct, possible count out of 300 |
|---|---:|---:|---:|---:|
| 0.5% at 100,000 years | 99% | 68% | 48% | 46–145 |
| 0.5% at 120,000 years | 72% | 45% | 34% | 0–103 |

**Even the most favourable pairing of the reported results puts exact joint recovery below half in both rows.** Zero in the second row means the separate tables cannot establish a positive minimum. It does not mean zero successes were observed. Requiring both correct answers and a Bayes factor of at least five gives 42–145 and 0–103. All counts use the entire set of 300 trials as denominator.

![The method often detects an additional pulse even when the fraction or date is hard to recover. Shaded bands bound joint recovery from the marginal tables.](neandreturn.png)

The paper describes frequent agreement of the most likely values with the simulation inputs. A value can win more often than any single rival and still lose in most trials. For example, with 0.5% at 120,000 years, the correct date leads with 45%. The estimated fraction is 0.25% in 35% of trials and 0.5% in 34%. A one-point difference is small at this sample size. At 60,000 years and 0.25% the joint result is much better, at least 217 out of 300.

## Which historical conclusions survive?

* **Another contribution is credible under the tested histories.** Both lineages show much stronger support for the best two-pulse setting than for the one-pulse baseline. The authors also report similar timing under alternative analyses. Table S11 reports fewer than one false detection per 5,000 null simulations at a threshold of five. With zero observed in 5,000 independent trials, a one-sided 95% upper limit on the underlying rate is about 0.06%. That calibration concerns the particular null used.
* **A shared encounter remains possible.** All five Chagyrskaya settings with a reported ratio of at least 20 also appear among the twelve for Vindija. Both leading dates are in that intersection at 0.5%. The statistics share reference data and evolutionary history. We do not multiply their scores. A discrete grid with 20,000-year steps cannot establish the duration of contact.
* **The geography needs separate evidence.** The [Misliya maxilla](https://pubmed.ncbi.nlm.nih.gov/29371468/) supports an earlier presence in the Levant. The [Qafzeh shells](../ecology/QAFZEH.md) connect an inland occupation to marine material. Those records make early movement through the region plausible. Neither identifies the people who contributed ancestry to Neanderthals. Repeated visits to a contact zone, longer residence and movement in both directions could leave related signals.

I would keep early contact separate from the [much deeper split and reunion](STEMDECODE.md) and from the [later Southwest Asian expansion](OOAHUB.md). A small group could transmit skills, take partners and disappear as a distinct population. Its importance to an exchange network would be hard to estimate from the fraction of DNA that survived. This analysis contains no direct evidence of boats or a particular political organisation.

## What the largest ratios measure

The supplement compares the best of 40 two-pulse settings with one baseline. The peak ratios are 123 and 67. If all settings within the alternative receive equal weight and displayed ratios are taken literally, the mean ratio lies between 15.625 and 29.625 for Vindija and between 5.05 and 22.55 for Chagyrskaya. These bounds use zero and 20 for the unlisted settings. This is a grid sensitivity calculation. Equal weighting is a choice, and changing the parameter grid changes that average.

One simulation detail deserves checking. Pages 16–17 describe 300 replicates per setting and rejection based on a distance threshold. If the reported ratios are raw ratios of accepted counts rounded to the nearest integer, the null could have supplied at most two accepted replicates for Vindija and four for Chagyrskaya. For example, three null acceptances would require at least 368 alternative acceptances to round to 123. A small denominator can make a large ratio unstable. The counts are inferred conditionally. Smoothing or a different calculation would require a different check.

## Reproduce

Run `sh replay_neandreturn.sh` here with curl, uv and Lean via elan. The [analysis](neandreturn.py) checks the source hash and reads tables S8–S12 in [Li et al., Science, 2024](https://doi.org/10.1126/science.adi1768). We use the published summaries. No genomes were processed or simulations of genomes rerun.

For each setting, allow every integer count compatible with rounding to two decimal places. Assume the three tables summarise the same trials and share a single null outcome. Among M trials choosing a second pulse, if x dates and y fractions are correct, the intersection runs from max(0, x + y − M) to min(x, y). The [independent check](test_neandreturn.py) solves an integer programme with one null cell and 400 combinations of date, fraction and evidence bin. It matches all four limits in each of ten settings. [Report](neandreturn.txt) · [Lean checks](NeandReturn.lean) for the 100,000-year count bound and the conditional denominator limit. Neither check validates the demographic assumptions.
