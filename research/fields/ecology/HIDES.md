# Did people work carnivore skins beside the tools they left behind?

> **Working note · open for review.** AI-assisted spatial reanalysis of published archaeological tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Contrebandiers%20hide%20working). One cave, one relevant marked bone in the tool layer.

[Who had the run of this cave?](DENS.md)

[What did people bring to a shellfish camp at El Mnasra?](MNASRA.md)

[What did people carry inland from the Mediterranean shore?](QAFZEH.md)

At Contrebandiers Cave on Morocco’s Atlantic coast, the three bone-tool fragments closest to a cut-marked sand fox jaw in layer IV-2 are all spatulate pieces, a form associated with working hides. They lie **0.49–0.51 metres from the jaw**. Two pieces fit together. A local concentration survives that correction, but the case for a dedicated work area depends on how we compare locations.

For a history around 100,000 years ago, I would include the possibility of people acquiring fur and processing hides on this coast. The same tools might have processed hides from larger prey. The evidence cannot connect this fox to a specific tool or finished product. Nor would skinning a small carnivore establish that people drove large predators away from coastal shelters.

## Which objects share a context?

The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8478944/) combines evidence from tool manufacture, polish and the anatomical distribution of cut marks. Skinning and scraping are different operations. One can cut off a hide with a stone edge, carry it away and work it later with a smooth rib tool.

I joined [Tables S2 and S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8478944.1/mmc1.pdf#page=7) by excavation layer. All seven spatulate entries among 62 bone-tool entries come from IV-2. Only one of the 16 carnivore specimens listed with marks consistent with skinning comes from IV-2. Eleven come from sector V, two from layer 4 and two from layer 7. These are specimen counts. The remaining bones and all tools from other layers are excluded from the distance comparison.

The age of the entire cave assemblage would be too broad a label for this association. The study gives a combined sediment luminescence age of 95.9 ± 4.1 thousand years for IV-2 and nearby equivalents. The two IV-2 estimates are 96 ± 8 and 101 ± 9 thousand years. The methods discuss mixed grains and the sampling tubes crossing an uneven boundary. The objects could have accumulated on different visits.

## How unusual is the cluster?

I ordered all 14 IV-2 tool entries by three-dimensional distance from the fox jaw. The nearest other tool entry lies 0.987 m away. Even if every recorded point, including the jaw, moved by up to 12 cm, the first three would remain closer than the nearest other type. The gap exceeds four times that radius. This is a geometric sensitivity check. We do not know how far the objects moved after deposition.

For each comparison I counted all ways of assigning the observed number of spatulate labels to the available positions. The table gives the fraction with a sum of distance ranks as low as the observed sum or lower. A low sum means the spatulate pieces tend to lie closer to the jaw.

| Treatment | Spatulate / total | All assignments | Keep counts within each square |
|---|---:|---:|---:|
| Fragments as listed | 7/14 | 125/3,432 (3.6%) | 3/20 (15%) |
| Count the refit once | 6/13 | 118/1,716 (6.9%) | 3/20 (15%) |
| Omit both joining pieces | 5/12 | 106/792 (13.4%) | 3/20 (15%) |
| Count refit once and omit the short comparison piece | 6/12 | 43/924 (4.7%) | 3/20 (15%) |

[Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8478944/#fig3) identifies the refit. Keeping either endpoint gives the same rank result, as does ignoring vertical distance. The methods describe individual recording above 25 mm and bucket centres for smaller finds. The last row omits one 19.85 mm comparison piece as a sensitivity check. The jaw table does not give its length, so its positional precision remains uncertain.

All four IV-2 tools in the jaw’s excavation square are spatulate fragments. Holding the counts by square fixed therefore removes much of the pattern being investigated. This is useful if excavation location or preservation explains the concentration. It could also remove a real work area. The unrestricted comparison assumes all positions are interchangeable. Both comparisons are exploratory and use the same jaw. The fractions give no probability that a workshop existed.

## What this adds to the coastal history

The inland [Ga-Mohana comparison](SPRINGS.md) and this cave both preserve evidence of technical activity. Here, processing animal skins could have supported clothing, bags, coverings or other equipment. None of those products survives in these tables. Demonstrating competition with large carnivores would require separate evidence such as the order of human and carnivore marks on shared prey, den deposits and occupation surfaces close enough in time to establish access.

## Replay

[Code](hides.py) checks the source PDF hash and reads the two specimen tables in memory. [Output](hides.txt) includes rank and nearest-run checks. A [second parser](test_hides.py) uses page positions and checks the unrestricted comparisons with exact Mann–Whitney calculations. [Lean](Hides.lean) computes the three rank counts by recursion and checks an ordering bound given distance errors. It does not validate the functional interpretation.

```sh
uv run --python 3.13 --with pymupdf==1.28.2 python hides.py > /tmp/hides.out
diff -u hides.txt /tmp/hides.out
uv run --python 3.13 --with pymupdf==1.28.2 --with scipy==1.18.1 python -m unittest test_hides
lean +leanprover/lean4:v4.36.0 Hides.lean
```
