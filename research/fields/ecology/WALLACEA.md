# What can one early tooth tell us about the first fishers of Timor?

> **Working note · open for review.** AI-assisted comparison of published workbooks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wallacea%20isotope%20cross-check). The two parsing methods below were run in one analysis. Independent verification against laboratory records is still needed.

[Which excavation squares also supplied the inland fish counts?](INLANDFISH.md)

**All four human teeth listed for inland Matja Kuru 2 have exact matches for both carbon and oxygen at coastal Asitau Kuru.** One pair includes the only human tooth in the study's earliest regional phase. The workbooks establish that the values match at the precision supplied. They cannot establish why, or whether any value needs changing.

This matters for the history we reconstruct. At face value, a marine contribution to one early diet is plausible. Evidence that an entire founding population depended on the sea is much thinner. The [fish remains](TUNA.md) independently document marine exploitation at the shelter. They cannot tell us how much fish any one child ate, and an enamel value cannot tell us whether a crew used the [Jaco channel](JACO.md).

## Which records carry the inference?

The [2020 study](https://doi.org/10.1038/s41467-020-15969-4) assigns the earliest molar's context to roughly 42,440–38,853 calendar years before present. The inland match comes from a context assigned to 11–9.5 thousand years ago. The other three matches fall in regional phase C on both sides. The coastal and inland site bins within that phase span 10–4 and 11–9.5 thousand years ago respectively. A shared phase code allows considerable separation in time.

I checked [Supplementary Data 1](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-15969-4/MediaObjects/41467_2020_15969_MOESM5_ESM.xlsx), [Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-15969-4/MediaObjects/41467_2020_15969_MOESM6_ESM.xlsx) and the [Figure 2 source sheet](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-15969-4/MediaObjects/41467_2020_15969_MOESM8_ESM.xlsx). The input sheets and plotting sheet agree on all 249 rows after aligning labels, including the use of stratigraphic labels for Alor human samples. Counting rows with multiplicity avoids dropping teeth that share a sample label.

| Study category | Rows | Distinct carbon–oxygen combinations appearing twice | Across different sites |
|---|---:|---:|---:|
| Human | 26 | 4 | 4 |
| Marine fauna | 105 | 2 | 1 |
| Terrestrial fauna | 118 | 1 | 0 |

All four human matches link the same two sites. Three pair an incisor with a molar. I checked the numeric cells using a workbook reader and separately as decimal strings from the underlying XML. I found the same four shared combinations with both approaches. The human and plotting files linked by the publisher also matched their PubMed Central archive copies byte for byte. These are multiple representations of the same observations. The [2025 correction](https://doi.org/10.1038/s41467-025-57105-0) concerns point placement in Supplementary Figure 16b. It does not discuss these cells.

## How much changes with the treatment of those pairs?

| Sensitivity choice | Human rows retained | Earliest human rows | Inland Matja Kuru 2 rows |
|---|---:|---:|---:|
| Accept both sides | 26 | 1 | 4 |
| Keep coastal side only for each match | 22 | 1 | 0 |
| Keep inland side only for each match | 22 | 0 | 4 |
| Withhold both sides | 18 | 0 | 0 |

No row was changed in the source files. These are hypothetical exclusions. If one side per pair is retained, eight of the sixteen choices retain the sole early row. Every such choice loses the matching inland observation. The choices have no assigned probabilities. If both measurements in each pair are valid, both belong in the record.

The most informative check would link the two isotope columns to the original instrument run and specimen catalogue at both sites. The study reports single measurements to conserve material. Both laboratory rounding and shared diet can produce matches. A record linkage or transcription issue is another possibility. The tables alone cannot select among these explanations.

## The local environmental comparison

Taking the early assignment as printed, its carbon value lies 5.4‰ above the highest of five land animals in the same site's broad 46–29 thousand year phase. It falls within the local marine range. Six of seven marine specimens reach or exceed it. The other eight human rows at Asitau Kuru are all at least 4.2‰ lower in carbon. Those comparisons concern different periods of enamel formation, potentially different ages and loose teeth that need not represent independent people.

The geographic scope changes the interpretation. At Makpan on Alor, six of eleven land animals in the site's 40–21 thousand year bin reach or exceed the early Timor value. Carbon-rich terrestrial foods, including plants using C4 photosynthesis, can complicate a marine interpretation. Makpan is a different island with a different time window. Its animals show the danger of a universal threshold. They cannot replace the local Timor baseline. Even the local fauna are proxies with species-specific diets and physiology. I do not convert the gap into a percentage of calories from fish.

An inland burial or isolated tooth can record food eaten elsewhere during development. A coastal shelter can accumulate a rich fish assemblage when only a few people fish. Families might move between habitats or exchange food. With one early observation, a community with specialist fishing households and a community where almost everyone ate marine foods could leave the same signal.

## A conditional count

To describe how concentrated the matches are, I fixed the early row and reassigned the 13 Timor phase C rows to the two focal sites, four slots each, leaving five elsewhere. There are 715 × 126 = 90,090 allocations when the order within a site is ignored. Exactly **48** place four distinct inland combinations among the coastal matches. The early counterpart must occupy one inland slot. Each of three remaining pairs must split across sites, giving eight orientations. Six singleton rows could fill the final coastal slot.

This exercise conditions on the observed repeated values. The sites and comparison were chosen after seeing the pattern. Different site ages, diets and preservation undermine exchangeability. The count is neither a probability of transcription error nor a test of migration. The animal rows have different taxonomic mixtures and serve only as a descriptive comparison.

## Reproduce

The [script](wallacea.py) downloads the three public workbooks into a temporary directory, verifies SHA-256 digests, and emits only [aggregate results](wallacea.txt). It uses the study's broad phase codes and keeps the original site labels. The [tests](test_wallacea.py) check exact matching and compare enumeration with a synthetic case. [Lean](Wallacea.lean) checks the conditional retention rule, arithmetic and a hypothetical perturbation of 2.6‰ on each side of the local carbon gap. That perturbation illustrates sensitivity and has no status as an estimated measurement error.

```sh
set -eu
uv run --python 3.13 --with openpyxl==3.1.5 python wallacea.py > /tmp/wallacea.out
diff -u wallacea.txt /tmp/wallacea.out
uv run --python 3.13 --with openpyxl==3.1.5 python -m unittest test_wallacea
lean +leanprover/lean4:v4.36.0 Wallacea.lean
```
