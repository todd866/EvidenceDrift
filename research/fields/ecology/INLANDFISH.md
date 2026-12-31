# Did marine fish reach inland Timor alongside the people whose teeth were tested?

> **Working note · open for review.** AI-assisted comparison of excavation tables and enamel sample contexts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Inland%20fish%20and%20enamel). The original specimen catalogue would help resolve the phase assignments and totals.

**Marine fish remains reached Matja Kuru 2, about 8 km inland today. The published fish counts cannot establish what the person with the strongest marine-compatible enamel signal ate.** That tooth came from a different excavation square. The fish counts also combine deposits from both sides of the proposed change in diet.

## Where the records meet

The [2023 fish study](https://doi.org/10.3389/fearc.2023.1201351) analysed squares B and DD together at Matja Kuru 2. Its excavation history distinguishes the original square D from the later square DD. The [2020 enamel workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7190613.1/41467_2020_15969_MOESM6_ESM.xlsx) assigns the four human teeth at this site to B, C and D, with two from D. Only one came from a square in the fish sample. The highest carbon value came from D.

All four teeth have a site phase of 11–9.5 thousand years ago (ka). The overlapping B tooth falls in the depth range of the fish study's 13–9.5 ka group. The pooling prevents assignment of even one marine specimen to that tooth's excavation unit. Different squares could still record activity by the same community. Enamel records a period of development and the place of recovery can be far from where a person grew up. The [unresolved matches across enamel samples](WALLACEA.md) give an additional reason to keep the fish evidence separate.

## A coastal connection survives a check for recent material

The shelter overlooks a lake basin. Sleepers and mojarras can occur in more than one habitat. I left both out of a narrower marine comparison. In the middle group Table 1 lists six firm Scombridae assignments (the family containing mackerels, bonitos and tunas), two tentative ones, one parrotfish and one grouper-family specimen. The six alone give a useful check.

The authors report that Mozambique tilapia arrived in the region in the twentieth century. Table 1 assigns one tilapia specimen to the middle group and 18 to the latest. Table 3 separately flags pieces with a modern appearance. I removed both categories in a sensitivity calculation, allowing every possible overlap because the joint labels are unavailable.

| Matja Kuru 2 group | Specimens | Modern appearance | Tilapia | Retained |
|---|---:|---:|---:|---:|
| Late Pleistocene | 15 | 0 | 0 | 15 |
| Transition, 13–9.5 ka | 96 | 1 | 1 | 94–95 |
| Late Holocene | 97 | 60 | 18 | 19–37 |

A tilapia specimen cannot also be one of the six firm scombrids under the table's classification. Only one middle specimen of any kind looks modern. **At least five of the six therefore survive this screen.** Dating those five would require more evidence. A recent specimen need not look modern. The introduced species in the middle grouping makes that distinction important. Five fragments could also come from one fish.

A household could have taken coastal fish back to the lake, received them from visitors, or carried provisions on a journey. A seasonal return to the same shelter could combine freshwater catches and food from the shore. A predator or later disturbance could also move remains. No cut marks were reported and the burning totals are pooled across taxa. I would include a connection between coast and interior in the reconstruction while leaving the transporter, regularity and terms of access open. The count cannot tell us whether inland people were excluded from coastal habitat.

## How much fishing happened after 11 ka?

The paper's 92.79% is reproducible as (96 + 97) / 208. This measures the share of recovered pieces in the two later groups. After the exclusions above it remains **88.3–89.8%**. The concentration in those groups survives.

But the transition group begins at 13 ka. If the oldest group predates 11 ka and the latest postdates it, the published grouping alone permits **14.7–89.8%** of retained pieces to be younger than 11 ka. The low endpoint places all transition pieces before the cutoff and keeps 19 latest pieces out of 129 total. The high endpoint places them all after it and keeps 132 younger pieces out of 147. These are possible allocations under the stated assumptions. They carry no probability weights. None measures effort, catch per year or consumption.

## What changes at Laili?

The [article PDF](https://public-pages-files-2025.frontiersin.org/journals/environmental-archaeology/articles/10.3389/fearc.2023.1201351/pdf) gives 291 earlier and 196 later specimens at Laili in Tables 1 and 3. I summed the taxonomic rows separately, counting nested identifications only once. The result is **291/487 = 59.75%** earlier. The discussion gives 491 specimens and an earlier share of 63.1%. Table 1 explicitly omits a potentially intrusive context. Even adding four specimens to the earlier group gives only 295/491 = 60.08%. Reaching 63.1% with 491 would require 310 earlier specimens. No integer numerator over 487 rounds to 63.1%. A different grouping could explain the difference. The early majority survives either reading.

Two other checks concern Matja Kuru 2. The tilapia minimum counts by phase sum to five, whereas the total cell prints 15. The fragmentary counts sum to 172, whereas the total prints 170. I used the phase specimen counts, which reconcile to 208. An independent check of the underlying records would be useful before revising any published total.

## Reproduce

From this directory the [script](inlandfish.py) fetches the article XML, its PDF and the public enamel workbook into a temporary directory, verifies their hashes and emits [aggregate results](inlandfish.txt). No specimen records are included here.

```sh
set -eu
uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python inlandfish.py > /tmp/inlandfish.out
diff -u inlandfish.txt /tmp/inlandfish.out
uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python -m unittest test_inlandfish
lean +leanprover/lean4:v4.36.0 InlandFish.lean
```

[Tests](test_inlandfish.py) check set overlap by enumeration, rounding and the age cutoff. [Lean](InlandFish.lean) checks the conditional bounds and the Laili rounding constraints. It does not determine the true age or habitat of a specimen.
