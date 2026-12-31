# What struck the forehead at Jebel Sahaba?

> **Working note · open for review.** AI-assisted reanalysis of published tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jebel%20Sahaba%20totals). The healing totals differ between two presentations of the same cemetery. The original classification history would help resolve the difference.

**Eight of 14 frontal-bone lesions were classified as projectile impact marks.** One contained embedded stone. The case descriptions also document a blunt injury at the glabella, between the brows. The same skull had a separate puncture with an embedded fragment above the eye. A forehead injury count would combine mechanically different events even within one person.

The [2021 reassessment](https://doi.org/10.1038/s41598-021-89386-y) places this Nile Valley cemetery in the Late Pleistocene, with direct dates spanning about 13,400 to 18,200 years ago. A group using a productive river corridor could face attacks at a distance, close encounters, or both. This record supports a substantial projectile hazard. It leaves open whether control of fishing grounds was at stake, how often people fought with fists, and where the dead had lived. The site is far later than the coastal occupations around 100,000 years ago.

## What the frontal count includes

I recovered integer counts from [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8159958/#Tab2). The first percentage describes the cranium as a share of all recorded lesions of a given type. The next describes the frontal bone as a share of the cranial subset. Each rounded percentage used here admits one integer at its denominator.

| Category | Entire skeleton | Cranium | Frontal bone |
|---|---:|---:|---:|
| All lesions | 139 | 29 | 14 |
| Traumatic including projectile | 107 | 23 | 11 |
| Projectile impact | 70 | 18 | 8 |
| Projectile with embedded stone | 20 | 3 | 1 |

The categories are nested. The eight frontal projectile entries comprise four drags, three punctures and one perforation. The other three traumatic entries fall in a combined category for perforations and blunt force trauma. Three further frontal lesions lack an assigned traumatic origin. **Moving one projectile entry into another category removes the strict majority among all frontal lesions.** Restricting the definition to marks retaining stone leaves only one confirmed by that criterion. A projectile can leave without depositing stone.

The frontal bone extends beyond the brow. The number of preserved brows that could be examined is unavailable here. Multiple marks can belong to one person or one strike. These totals cannot estimate the probability of taking a punch, compare survival by brow size, or supply an impact distribution for the [paired contact simulation](TRANSFER.md). Distinguishing strike mechanisms also matters in the [California comparison](CALTRAUMA.md).

## Which findings about repeated injury survive a recount?

I compared [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8159958/#Tab1) with [Supplementary Table S2, PDF pages 17–18](https://pmc-oa-opendata.s3.amazonaws.com/PMC8159958.1/41598_2021_89386_MOESM1_ESM.pdf#page=17). Each line below counts people once per category among 61 people. A person with both healing states enters both marginal counts. Trauma excludes lesions of unknown origin and includes projectile marks.

| Category | Either state in both sources | Healed, Table 1 / S2 | Unhealed, Table 1 / S2 | Both states in both sources |
|---|---:|---:|---:|---:|
| All lesions | 41 | 38 / 37 | 19 / 20 | 16 |
| Trauma | 38 | 32 / 31 | 16 / 17 | 10 |
| Projectile | 25 | 12 / 11 | 16 / 17 | 3 |
| Embedded stone | 11 | 4 / 4 | 8 / 8 | 1 |

Every mature and immature subtotal checked in Table 1 matches S2. For example, ten mature plus one immature with healed projectile marks gives 11, while the total column says 12. The [article PDF, page 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8159958.1/PMC8159958.1.pdf#page=4) also prints that discrepancy. The repeated shift is consistent with a classification change somewhere in the reporting process. It does not identify a cause or justify changing an individual record.

The two versions give **16/61 (26.2%) or 17/61 (27.9%)** with unhealed projectile marks. Both give the same number for unhealed trauma as for unhealed projectile marks within each version. Since the latter is a subset, everyone with unhealed trauma has at least one unhealed projectile mark under either accounting.

Of the ten people with both healed and unhealed trauma, three have projectile marks in both states. One has embedded stone in both. The other seven have earlier trauma of less certain mechanism. The strongest evidence for repeated projectile exposure comes from the narrower counts. The authors use evidence of repair implying at least several weeks of survival. These classifications do not determine exact injury dates, attackers, intent, or whether the unhealed injuries caused death. The cemetery could preferentially represent people exposed to violence.

## Replay

From this directory the [script](sahaba.py) fetches digest-checked article XML and the supplement into memory. It compares text fields with the positions of all printed marks in the PDF, verifies that embedded stone is nested within projectile marks and checks both age subtotals. The two readings share a PDF and extraction library. They cannot validate the original diagnosis. Only [aggregate results](sahaba.txt) are stored.

```sh
set -eu
uv run --python 3.13 --with pymupdf==1.28.2 python sahaba.py > /tmp/sahaba.out
diff -u sahaba.txt /tmp/sahaba.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_sahaba
lean +leanprover/lean4:v4.36.0 Sahaba.lean
```

[Tests](test_sahaba.py) check every rounded numerator through denominator 139, an impossible percentage and nested synthetic observations. [Lean](Sahaba.lean) checks the conditional frontal count, subset equality and overlap arithmetic.
