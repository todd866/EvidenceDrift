# Can two panel scores tell us which gastric cancer marker works?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLISCOPE.md). Please use public evidence only.

[Zhou et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8464305/#t0001) gives plasma marker hsa_circ_0061276 an AUC of **0.912**. [Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6580317/) give it **0.851** and assign **0.912** to the combination with hsa_circ_0001017. Their individual AUC for 0001017 is 0.849. [Ouyang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7345955/) distinguish the plasma pair at 0.912 from plasma plus tissue at 0.966. [Li's abstract](https://pubmed.ncbi.nlm.nih.gov/29098316/) confirms combined use at 0.966. The precise breakdown comes from secondary reports and remains subject to checking against the original analysis.

There is a direct citation failure. In Zhou's PDF, page 4 points to Li at reference 46. Page 8 gives **both** gastric markers reference 47, a [lung cancer study of 0000190](https://pubmed.ncbi.nlm.nih.gov/32629833/). The XML links agree with the print. Replacing 47 with 46 would fix where a reader lands while leaving the performance attribution unresolved.

## How far does this travel?

The [screen](liscope.py) checks 127 open-access articles indexed in Europe PMC as citing Li on 1 January 2027 UTC. Seven XML table rows in six papers contain either marker ID and exactly 0.912 or 0.966. A row records the labels printed together, which can differ from the test described elsewhere in the same article.

| AUC | Both marker IDs in one row | One ID per row |
|---|---|---|
| 0.912 | [Plasma pair](https://pmc.ncbi.nlm.nih.gov/articles/PMC8674396/#Tab1) | [0061276 alone](https://pmc.ncbi.nlm.nih.gov/articles/PMC8464305/#t0001) |
| 0.966 | [Tissues and plasma combined](https://pmc.ncbi.nlm.nih.gov/articles/PMC13441121/#T1), [plasma label](https://pmc.ncbi.nlm.nih.gov/articles/PMC6856571/#T2), [pair in plasma table](https://pmc.ncbi.nlm.nih.gov/articles/PMC6094918/#Tab2) | [Two rows entering a pooled analysis](GASREPEAT.md) |

The issue recurs at two levels. A pair becomes one marker. A test incorporating tissue becomes a possible blood test on paper. The latter changes what a clinician would have to collect. Even a perfectly transcribed number can describe the wrong diagnostic procedure.

This targeted search misses rounding, image tables, other identifiers and narrative-only reports. Six is the number of matching papers, not a random sample or an error-rate denominator. Shared numbers cannot tell us who copied whom. We have no evidence here of use in guidelines.

## What information was lost?

For a score without ties, AUC is the fraction of case–control pairs where the case scores higher. The [Lean witness](PanelScope.lean) uses 500 synthetic comparisons and adds two plasma readings, then a tissue reading. Swapping the two marker channels in every comparison preserves both sums exactly.

| Quantity | Original | Swapped |
|---|---:|---:|
| Two plasma readings | 456/500 | 456/500 |
| Plasma plus tissue | 483/500 | 483/500 |
| First marker | 425/500 | 281/500 |

The two panel AUCs leave a **28.8 percentage point** ambiguity in this example. Any single estimate based solely on those inputs must miss by at least 14.4 points in one world. Lean 4.37.1 checks the counts, tie exclusion, invariance and impossibility of exact recovery in these two worlds. The half-gap is arithmetic. This example assumes additive scores and does not reconstruct Li's patients or scoring rule.

An evidence graph needs the marker set, specimen set, combining rule and evaluation cohort on the test itself. A component link alone cannot carry its accuracy. The checker pins the article IDs, ordered XML digest and PDF hash.
