# What did people take with them when Sundaland drowned?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published regional estimates and a teaching model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sundaland%20regional%20areas). An alternative regional mask or endpoint convention would help resolve the land-loss comparison.

Imagine a family that can no longer return to the mouth of a river. The sea has moved inland, the channel has changed course and somebody else already uses the next good landing. The people who know how to build a boat could still be welcome there. The family that controlled access to the old landing may have lost almost everything.

**Rising water can destroy a source of political power while increasing the value of portable skills.** For reconstructing earlier shores, I would give particular weight to the survival of relationships across settlements. A chain of hosts could allow people to follow a moving estuary. Refusal could divert them to a river valley. Both processes might leave descendants inland. The fate of technical knowledge depends partly on who was allowed to learn.

Sundaland gives us a large, relatively recent example of what losing a coastal plain meant. It is an analogy for the much older problem of human complexity around 100,000 years ago. It cannot date the emergence of seafaring or tell us how those earlier communities were governed.

## Where did pressure increase?

The [2023 genomic and geographical study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9899273/) links sea-level rise to movements from Southeast Asia towards South Asia. I recalculated the regional comparison from all 48 ages in [Supplementary Table 1D, pp. 34–35](https://pmc-oa-opendata.s3.amazonaws.com/PMC9899273.1/42003_2023_4510_MOESM1_ESM.pdf#page=34). The article uses genetic effective population sizes (Ne) inferred for Kensiu and Dai as proxies for the two regions. The index below divides each estimate by its regional land area. Its change combines the change in Ne and the inverse change in area. The common area unit cancels.

| Thousands of years ago, older to younger | Island land lost | Mainland land lost | Island index change | Mainland index change |
|---|---:|---:|---:|---:|
| 26 to 6.5 | 53.6% | 34.8% | 8.65× | 10.28× |
| 20 to 6.5 | 52.4% | 34.0% | 4.78× | 7.43× |
| 20 to 11 | 40.4% | 21.1% | 3.00× | 2.64× |
| 12 to 9 | 23.8% | 15.6% | 1.67× | 2.79× |
| 12 to 8 | 28.1% | 19.3% | 1.77× | 2.92× |

Three conclusions change how I read this history.

1. **The geographical asymmetry is substantial.** For 20 to 11 thousand years ago, island area falls from 106,491 to 63,490 table units and mainland area from 80,285 to 63,316. I get 40.4% and 21.1% loss. The article gives 45% and 26% for that interval. Moving the end to 10 thousand years gives 44.6% and 25.0%, closer but still different. I would use the table values until the mapping between the text and the underlying regions is clear.
2. **The large island increase is reproducible with a long baseline.** The 8.65-fold rise combines a 4.02-fold change in Ne with a 2.16-fold land multiplier. Starting at 20 instead of 26 thousand years leaves a similar land multiplier but almost halves the overall estimate. Both starting dates fall within the study's glacial framing.
3. **A higher level and a faster increase point in different directions.** During the proposed Kensiu–Birhor contact interval of 12 to 9 thousand years ago, the island index starts at 1.88 times the mainland value and ends at 1.12 times. Mainland Ne rises 2.35-fold against 1.27-fold on the island side. The same broad pattern holds for the proposed Kensiu–Dai interval of 12 to 8 thousand years. Mainland Southeast Asia is an intermediate region in this argument, not the South Asian destination.

I would keep rising water as a serious reason for movement. I would put less weight on a simple story in which crowding rose on one side and people moved into empty space on the other. The island region had a higher index at both ends of the shorter windows, so a persistent difference in levels remains plausible. At 10.5 thousand years the ordering briefly reverses. The genetic estimates change in coarse steps. No individual crossing can be timed from this reversal.

Ne depends on ancestry, population structure and reproduction. It does not count residents. Indeed the table's island Ne falls from 32,028 to 1,466 between adjacent rows at 6.5 and 6 thousand years while land area changes by less than 0.3%. Treating those steps as a census would require a remarkable history. Productive shoreline, freshwater and safe travel can all change differently from total area. The paper also uses separate genomic evidence to argue for direction. This check neither refits those genomes nor establishes forced migration. The two regional estimates share a modelling framework and the table supplies no joint error distribution.

## What an inland population might inherit

Use the 20 to 11 thousand year area contrast as the scale of a thought experiment. Collapse the long transition into one redistribution. Keep all residents of the remaining land. Give the lost area a relative starting density w and let a fraction a of its inhabitants join the remaining population. With retained area fraction k, the newcomers' share is

    (1 − k) w a / [k + (1 − k) w a].

| Earlier density on submerged land relative to retained land | One quarter join | Everyone joins |
|---|---:|---:|
| One quarter | 4% | 14% |
| Equal | 14% | 40% |
| Four times | 40% | 73% |

A dense coast with restricted entry and uniform settlement with free entry can leave **exactly the same newcomer share**. The others could settle elsewhere. The calculation assumes nested land areas, no births or deaths and one receiving population. It illustrates the ambiguity even before thousands of years of demographic change. It supplies no ancestry estimate for a living community.

Now start with the same 40.38% newcomer share in both histories. Give only newcomers a transferable skill initially. Assume equal reproductive success and random mixing, so mean newcomer ancestry stays fixed in expectation. Each child has one family teacher and one independently sampled outside teacher. A skilled family teacher succeeds with probability 0.8. A skilled outside teacher succeeds with probability h. If the current skilled fraction is x, the next is

    1 − (1 − 0.8x)(1 − hx).

After ten generations the expected large-population skill fraction is **4.3%** with no outside instruction, **24.0%** with h = 0.2 and **82.5%** with h = 0.6. In the last case the skill spreads whenever its frequency is positive and below five sixths. A marriage network could carry ancestry through the interior while specialised training disappeared. Conversely, a small community of teachers could have far more influence on technology than its ancestry share suggests.

These teaching rates are illustrative. Boatbuilding requires materials, practice and often several teachers. A skill whose use disappears inland could vanish even faster. Kin restrictions could keep it concentrated in particular families. The [Oakhurst sequence](OAKFLOW.md) illustrates the independent problem of interpreting technological change within a persistent regional ancestry. Neither case warrants reading political institutions or exposure to violence from ancestry. The next comparison I would prioritise is where transferred techniques remain useful upriver, while control over access to the original shore has disappeared.

## Reproduce

Run from this directory with curl, uv and Lean installed.

~~~sh
set -eu
uv run --python 3.13 --with pymupdf==1.28.2 python sunda.py > /tmp/sunda.out
diff -u sunda.txt /tmp/sunda.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_sunda
lean +leanprover/lean4:v4.36.0 Sunda.lean
~~~

[Source](sunda.py) · [output](sunda.txt) · [tests](test_sunda.py) · [Lean](Sunda.lean). The script checks the supplement digest and all 96 index entries allowing half a printed unit on Ne and the index. Calculations use printed Ne and area. Lean checks the land contrast, the 12 to 9 comparison and the scaled teaching threshold. None of those arithmetic checks establishes the proposed social history.
