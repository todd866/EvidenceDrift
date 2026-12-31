# How wet was the inland alternative around 105,000 years ago?

> **Working note · open for review.** AI-assisted chronology analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Ga-Mohana%20springs). One shelter and nearby carbonate deposits.

[Fox remains and hide-working tools on the Atlantic coast](HIDES.md)

At Ga-Mohana Hill, about 665 km from the modern coast, the shelter contains stone tools, worked ochre, calcite and ostrich eggshell. The [excavation study](https://doi.org/10.1038/s41586-021-03419-0) dates the sediment containing these finds to 105,200 ± 3,300 years ago. Nearby deposits record water flowing down the hillside around the same broad period. An inland spring could have been a destination in its own right.

I would reconstruct a **changing network of attractive places**. Reliable springs could draw repeated visits and make routes through the interior worth learning. People might carry knowledge between those places and the coast. An alternative is that groups developed similar skills independently around different reliable resources. A third possibility is that people used this shelter during relatively dry breaks. The dates leave room for all three.

## What survives at each site?

At [Blombos Cave around 100,000 years ago](https://pubmed.ncbi.nlm.nih.gov/21998386/), two abalone shells held an ochre-rich mixture associated with grinding and pounding equipment. That directly links a marine material to a multistep process. The ultimate purpose of the mixture is less certain.

At Ga-Mohana the worked ochre supports use of pigment material. The excavation team argues for deliberate collection of calcite and discusses ostrich eggshell containers. The surviving fragments leave more room for other uses, including food remains. Even a secure container would leave its contents, ownership and place of invention open. Comparing the sites gives evidence of technical activity in both settings. It cannot establish that the same practice spread between them, or which habitat supported more people.

## How close are the water dates?

Tufa is carbonate deposited by water. The [local study, Table 1](https://doi.org/10.1371/journal.pone.0270104) gives 33 uranium-thorium dates. Five older than 90,000 years come from cascade deposits with labels beginning 18–16 and 18–17. The researchers describe episodic growth. Combining their broad age ranges into one continuous wet period would add an assumption.

| Treatment of five old dates | Combined intervals, thousands of years ago | Fewest distinct dates consistent with the boxes |
|---|---|---:|
| One standard error either side | 101.05–104.50, 104.80–107.00, 109.10–112.10 | 3 |
| Two either side | 99.70–113.60 | 2 |

For example, the three 18–17 measurements all admit 102,300 years and the two 18–16 measurements both admit 108,100 years at the wider setting. That puts every sampled growth date 2,900 years from the central shelter estimate. The 18–16.2 range alone guarantees at least one within 2,900 years **if the shelter date is fixed at its centre** and all dates are inside their boxes. Other assignments allow exact coincidence. These are arithmetic possibilities, ignoring within-deposit order and growth rates. Two dates could also belong to one long wet episode. A gap between measurements does not imply drought.

## Allowing both clocks to move

I drew ages around the published estimates using normal errors, treating the sediment age as a single shared draw for all comparisons. The table shows how often a sampled tufa date falls within the stated distance of the shelter date. I integrated over that shared age and checked the oldest comparison by simulation.

| Shelter age, thousands of years | Within 500 years | Within 1,000 | Within 2,000 | Within 5,000 |
|---|---:|---:|---:|---:|
| 105.2 ± 3.3 | 35% | 59% | 84% | 99% |
| 30.9 ± 1.8 | 19% | 37% | 60% | 97% |
| 14.8 ± 0.8 | 5% | 9% | 20% | 64% |

The broad 100–114 thousand year window contains 94% of the oldest sediment-age distribution. Requiring a dated deposit within 1,000 years gives 59%. These answer different questions. Neither is the probability that a family at the shelter had access to water.

The oldest result falls to 29% using just the two 18–16 dates and 35% using the three 18–17 dates. Keeping all five but making the errors perfectly correlated within each label prefix gives about 56%. The first comparison changes how many chances there are for a close date. The second keeps the samples and changes their dependence. The baseline uses independent tufa errors, halves the reported two-sigma widths and ignores shared dating biases. No adjustment estimates the chance of preserving or sampling a deposit. The three occupation estimates also span different amounts of time and have different precision.

A spring can support occupation between dated growth events. Conversely, carbonate growth at one point on a slope cannot establish year-round drinking water, a safe route between springs, game density or exclusive access. This is why I would allow a productive inland habitat in a coastal history without assuming either permanent inland abundance or displacement from the shore.

## Replay

[Code](springs.py) pins the extracted age and uncertainty fields from the publisher with [an archive fallback](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9299332/fullTextXML). The three sediment dates are transcribed from the excavation study. [Output](springs.txt) includes 400,000 draws per correlation setting. [Tests](test_springs.py) compare the integral against the analytic one-date normal difference and enumerate endpoint covers. [Lean](Springs.lean) checks the two-date witness and the fixed-centre bound in integer years. It assumes the printed intervals.

```sh
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python springs.py > /tmp/springs.out
diff -u springs.txt /tmp/springs.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_springs
lean +leanprover/lean4:v4.36.0 Springs.lean
```
