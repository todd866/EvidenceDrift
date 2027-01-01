# How much mammoth is in a “mammoth diet”?

> **Working model check · open for review.** AI-assisted comparison of two isotope calculations. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Buran-Kaya%20protein). Independent evidence on edible plants and freshwater animals in the local food web would change this analysis.

**The mixed diets that fit the [Buran-Kaya amino acid measurements](AASOURCE.md) face a problem with total collagen nitrogen. So do the land-only diets.** In a simple joint calculation all three human samples have higher nitrogen than we can explain with the measured land animals and the model's central assumptions. The calculation also misses some local predators. We would keep the evidence for mammoth use and leave the share of the whole diet open.

## What was the denominator?

A [2021 review, p. 8](https://ipae.uran.ru/sites/default/files/publications/users/The_Paleolithic_diet_of_Siberia_and_Eastern_Europe.pdf#page=8) describes mammoth as 40–70% of the total diet at this Crimean site and rules out aquatic food. [The 2017 site study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533724/) describes an upper contribution around 40–50% of **meat protein**. Its prey calculation allocates shares among deer and horse, saiga, mammoth and hare. It includes no plant or fish category. The review also cites [a 2019 study](https://doi.org/10.1038/s41598-019-41033-3) on European diet and mobility. The four-prey calculation alone cannot supply the review's total-diet percentage.

For illustration, take mammoth at 40–50% of land meat. With 20% of protein from land meat that becomes 8–10% of all protein. With the no-fish land meat fractions from the amino acid equation, the same multiplication gives 20.5–30.3% across the samples. Neither calculation gives calories. The percentages illustrate the conversion and are not estimates from a joint statistical fit.

## Can one set of shares explain both measurements?

The original paper used separate analyses. We impose an extra assumption that the same protein shares combine linearly for the amino acid difference, bulk carbon and bulk nitrogen. Different routing of nutrients into collagen could break this assumption. For each human sample we fix the land meat share at the value needed by the amino acid equation with no aquatic foods. Then we ask how high nitrogen could get while matching measured carbon.

* For land meat, we average the 12 herbivores in Table 2 into the four published prey groups and add the study's central consumer shifts of 1.1‰ carbon and 3.8‰ nitrogen.
* For plants, we lack a person living entirely on local plants. As a sensitivity test, we allow the hypothetical plant-fed consumer to match any weighted combination of the 12 plant-eating animals, including the mammoth ivory. This assumes humans and those animals could access similar plant baselines. It gives the calculation considerable flexibility, but excludes unmeasured habitats and physiological differences.
* We maximise total nitrogen over every nonnegative combination of these sources satisfying both shares and the carbon value. We use measured means without the original Bayesian model's uncertainty. Results are in ‰.

| Sample | Observed nitrogen | Maximum with no fish | Maximum with no fish, higher meat shift | Maximum if entirely land meat, ignoring amino acids |
|---|---:|---:|---:|---:|
| BK3-07-01 | 15.4 | 14.78 | 15.45 | 16.30 |
| BK3-12-01 | 16.8 | 14.43 | 15.02 | 16.07 |
| BK3-11-01 | 15.8 | 14.30 | 14.87 | 16.02 |

The higher meat shift adds one reported standard deviation, taking 3.8 to 4.9‰. Allowing selection of individual prey specimens instead of group means leaves the three central no-fish maxima unchanged to two decimals. Removing the single mammoth ivory sample from both sets of sources lowers them to 10.30–11.35‰. A fragment from ornament manufacture carries enormous weight here. It documents access to ivory. Its place of origin and the frequency of local mammoth meals remain separate questions.

## Could freshwater foods close the gap?

With land meat at 20% and aquatic herbivores at 12–16% as in the earlier examples, we can leave aquatic carbon completely free. Even then the required nitrogen of a hypothetical consumer eating only that aquatic source is at least **25.45, 38.47 and 32.49‰** respectively. These are implied consumer values, not measurements of fish. Restricting that consumer's carbon to an illustrative −19‰ raises the required nitrogen to 26.40, 40.36 and 34.72‰.

The reason is simple. Switching plant protein to meat adds at most 3.8‰ of nitrogen per full share in this model, and costs 7.6‰ of amino acid difference. The two aquatic alternatives use 19.4 or 27‰ of that difference. To improve on the nitrogen ceiling before matching carbon they must exceed 12.6 + 19.4/2 = 22.3‰ or 12.6 + 27/2 = 26.1‰ respectively. Under those ceilings the maximum is 14.9‰ even for the sample with the largest amino acid difference. No local aquatic measurements establish the ceilings.

## How seriously should we take the mismatch?

We ran the same land-only calculation on the six local canids. Three fox samples fell inside the feasible nitrogen range. Two fell below it by 0.96 and 0.88‰. The wolf's amino acid difference alone implies 107% meat. These animals have unknown diets and may have eaten other prey. This is a check on transferring fixed assumptions across consumers, not a validation sample.

The result weakens a literal reading of both reconstructions. Hunting, gathering and use of different catchments could all coexist. To infer their relative importance we would need to know whether the people, their prey and the ivory actually drew on the same food web, and how much of each food's carbon and nitrogen reached collagen.

## Reproduce

Run `sh replay_aasplit.sh` with curl, uv and elan. [Code](aasplit.py) verifies the paper, extracts Table 2 and solves the linear programmes. [Results](aasplit.txt) include alternative carbon values, all six canids and omission of ivory. [Tests](test_aasplit.py) check known extrema and infeasible cases. [Lean](AaSplit.lean) checks the conditional nitrogen bound and the 20% denominator conversion. The biological assumptions and optimisation are outside the proof.
