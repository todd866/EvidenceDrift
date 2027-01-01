# Could a small diving workforce change an island's gene frequencies?

> **Working reconstruction · open for review.** AI-assisted comparison of published model summaries and simulated histories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jeju%20selection%20and%20recruitment). A historical estimate of participation during the reproductive years would help most.

[A settlement simulation](DIVERFLOW.md) checks how the timing of arrivals and eligibility for diving change a survey’s estimate.

Imagine two island communities where a tenth of women dive. In one, recruits come from across the island. In the other, experienced divers teach their daughters first. If an inherited physiological difference helps women leave more surviving children only while they work underwater, the second community can concentrate the advantage in families that keep doing the work.

**Who learned to dive matters for interpreting a genetic signal shared across an island.** The [Jeju study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12129667/) reports evidence of selection and an association between rs66930627 and maximum diastolic pressure during a simulated dive. The researchers propose that diving during pregnancy could have favoured the C allele. They did not measure a reproductive advantage from carrying it. I asked how large that advantage would need to be if diving alone explained the fitted recent change.

[Historical age counts](COHORTS.md) show how quickly the workforce changed. On Jeju, the number of divers under 50 fell from 12,190 in 1970 to 58 in 2016. Neither count tells us how many women dived during pregnancy.

## Specialists in generalism

[Singh and Glowacki](https://doi.org/10.1016/j.evolhumbehav.2022.07.003) propose diverse histories of social organisation among Late Pleistocene foragers. [Roberts and Stewart](https://doi.org/10.1038/s41562-018-0394-4) ask how humans occupied such a range of environments while specialising locally. Here is a further possibility at the household scale. A community can draw on the skills of divers, boat builders and inland hunters while few individuals master all three. Rights to a reef might stay in particular families for generations while marriage connects those families to the rest of the population. A change in access could redistribute skills much faster than it changes ancestry.

**How much of that arrangement could we see in descendants?** Start with a hypothetical variant at 60% frequency in a tenth of households and absent elsewhere. Its island frequency is 6%. Children of both sexes inherit one copy of the locus from each parent and stay in their mother's group. For 10% of births the father comes from a random draw across the island, including the mother's group. Otherwise he comes from her group. Both groups retain fixed population shares. This experiment tracks one allele. It cannot track a whole combination of traits through recombination.

After 45 generations with no selection, frequency falls to 11.37% in the core and rises to 5.40% elsewhere. **81.05% of all copies now sit outside the core**, even as island frequency stays at 6%. If every father is drawn island-wide, 87.19% of copies are outside after just five generations. With no contact the variant stays confined to the core. For an island-wide draw probability m, neutral transmission multiplies the frequency gap by 1 − m/2 each generation. [Two Lean identities](IslandWork.lean) check this contraction and conservation of the weighted mean in scaled integer units.

Now give core mothers with two copies a 2.1% advantage over those with none, half that for one copy, within their group. This borrows a number from the study below purely for scale. Keep the 10% island-wide draw probability and vary when the advantage applies. The horizon of 3,700 generations spans roughly 100,000 years at 27 years per generation. It deliberately stretches the assumptions of a closed population, stable household boundaries and no drift. These are imaginary histories unrelated to the age of diving on Jeju.

| Generations with an advantage | Final core | Final other | Final island |
|---|---:|---:|---:|
| None | 6.00% | 6.00% | 6.00% |
| First 740 | 9.35% | 9.35% | 9.35% |
| First 20 of each 100 | 8.95% | 8.94% | 8.94% |
| Last 740 | 9.67% | 8.76% | 8.85% |
| All 3,700 | 36.81% | 34.39% | 34.63% |

Early selection acts while the allele is still concentrated among people who benefit. Once that advantage ends, mixing erases the difference between groups while preserving the island gain. Even with recurring selection the final gap can be tiny. Continuous selection yields a much larger gain and depends on a particularly demanding assumption about persistence. Present-day similarity alone leaves open both a long history of specialist work and a history with no such advantage. To distinguish them I would look for changes in access to fishing grounds, recruitment across families and evidence of movement between communities alongside genetic samples from different periods.

## How well does the study date the change?

The study compared three histories against neutrality. It fixed two alternative dates for a change in selection, 45 or 259 generations ago. The authors used 27 years per generation and looked back 450 generations. I reconstructed relative support from the printed probabilities.

| History | Reported p versus neutrality | Twice log likelihood ratio | ΔAIC | Akaike weight |
|---|---:|---:|---:|---:|
| Constant selection | 0.000033 | 17.24 | 0.34 | 0.351 |
| Change 45 generations ago | 0.000056 | 19.58 | 0 | 0.416 |
| Change 259 generations ago | 0.000100 | 18.42 | 1.16 | 0.233 |

The 45-generation model leads narrowly. Its weight ranges from 0.407 to 0.425 across rounding extremes. Against constant selection its improvement is 2.34 on the twice-log scale, giving a nominal one-extra-parameter p of 0.126 for that fixed comparison. The [supplement, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12129667/#supplementary-material1) gives positive estimates in both periods, 0.004 earlier and 0.021 later. The proposed date of 1,215 years ago was an input. Even the winning model allows selection long before then.

I assumed a common neutral likelihood and inverted the chi-square tail with one degree of freedom per fitted coefficient, following [CLUES2's calculation](https://github.com/avaughn271/CLUES2/blob/b20dc5df6b8e6c93a1cfaf2ea6d0f09d04f4c52b/inference.py#L417-L419). I subtracted twice the log likelihood ratio from twice the parameter count and normalised exp(−ΔAIC/2). These weights compare the three candidates conditional on the reconstructed genealogy and demographic model. The same locus was selected from a scan. The weights cannot assign probabilities to historical causes.

## A benchmark for the size of the change

For the shorter Jeju comparison I reset all groups to the same starting frequency and allow their shares of births to differ.

I used the [CLUES2 default additive convention](https://github.com/avaughn271/CLUES2/tree/b20dc5df6b8e6c93a1cfaf2ea6d0f09d04f4c52b). Relative reproductive contributions for zero, one and two C copies are 1, 1 + s/2 and 1 + s. In a large randomly mating population with s = 0.021 in both sexes, starting at **23.56%** gives the study's reported **33%** after 45 generations. Starting at today's reported mainland frequency of 7% instead gives 10.74%. The mainland value is a comparison only. Neither starting value is an ancient observation.

I then kept the 23.56% starting point and the 33% endpoint fixed. Women working as divers alone receive a genotype-dependent benefit. Men and other women have equal expected output across genotypes. Each generation, the simulation tracks genotype frequencies separately in the three groups. Fathers are sampled from the whole male population. Mothers contribute in proportion to their expected output. Sons inherit from the whole pool. Daughters fill a fixed share of diving places either at random or with first priority to divers' daughters, randomly allocating places within each category. Every child inherits one copy from each parent at this locus.

| Hypothetical fraction of women diving | Random recruitment | Daughters first | Daughters first and double baseline output |
|---|---:|---:|---:|
| 10% | 42.2% | 36.9% | 16.6% |
| 25% | 16.9% | 16.0% | 8.4% |
| 50% | 8.4% | 8.3% | 5.6% |

Entries are the **required advantage in expected reproductive contribution of two-copy over zero-copy divers**, rounded to tenths of a percentage point. A one-copy diver gets half that increment. In the last column divers of every genotype already contribute twice as many offspring on average as otherwise equivalent non-divers before applying the genotype effect. This is a deliberately strong assumption about family success. No column estimates actual Jeju fertility or historical workforce size.

With random recruitment at 10% participation, simply giving divers the population coefficient of 0.021 ends at 23.99%. The gap arises because only a small fraction of parents receive the advantage. At one generation, starting with common random-mating genotype proportions and equal baseline output, the coefficient required for divers is 2s / [f(1 − ps)], where p is the initial allele frequency and f is the share of women diving. The simulation follows the changing group distributions for all 45 generations.

## What history would I carry forward?

I would keep a shared island history, occupational training and inherited physiological variation in the same reconstruction. The study found a larger heart-rate drop in divers than in other Jeju women. That fits training, but recruitment and continued ability to work could also shape the difference. [Jeju's fishing communities](https://contents.history.go.kr/front/tz/view.do?levelId=tz_b63) regulate harvesting seasons and catch. Access to work can change on a different timescale from ancestry.

A narrow pregnancy-only explanation has a large quantitative burden if few women were exposed. More widespread participation, benefits extending beyond diving, family differences in reproductive success or another trait linked to this marker could change that assessment. Drift through a bottleneck and migration could also change the trajectory. The simulations omit drift and off-island migration and does not refit the original population-genetic model. It cannot infer how much selection was caused by diving.

For much older shores, [fish in a household's diet](../ear-canal/WETEARS.md) tells us little about the fraction of parents exposed to repeated immersion. Even an inherited response to diving would leave a separate question about [which anatomy changed](BAJAU.md). This comparison provides no evidence that light skeletons or smaller brows were favoured.

## Reproduce

Run `sh replay_islandwork.sh` here with curl, uv and Lean via elan. The [script](replay_islandwork.sh) downloads and hash-checks the article and supplement through the [analysis](islandwork.py). [Results](islandwork.txt) · [tests](test_islandwork.py) · [Lean](IslandWork.lean). Tests check transmission, one-generation equivalence and population accounting. Lean checks the cleared single-generation threshold between 0.422 and 0.423 for 10% participation on a frequency grid from 0.235 to 0.330. The multi-generation estimates are numerical. Only published summaries enter this analysis.
