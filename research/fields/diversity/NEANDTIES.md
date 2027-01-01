# How robust is the western Neanderthal lead in living genomes?

> **Working figure audit · open for review.** AI-assisted analysis of aggregate chart heights. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Neanderthal%20tract%20ties). Counts of tied winners by reference combination would resolve the biggest remaining uncertainty in this check.

[Did the earliest modern humans in Eurasia already show a western lead?](NEANDEARLY.md)

**The two western genomes win substantially more comparisons than the two eastern genomes. Even giving the eastern pair every win by a fifth genome leaves the western pair ahead by about 1.9 to 1.** That is evidence about genetic relatives of the people who contributed DNA to living humans. Several very different meeting places remain possible.

## Two meanings of west

[Massilani et al.](https://doi.org/10.1073/pnas.2534576123) describe two western Neanderthals from Croatia and Belgium and two eastern ones from Denisova Cave. Chag8 comes from Siberia too, but belongs to a distinct population related to the western pair. A population could move east and meet modern humans there, or meet them farther west before moving. Descendants carrying similar DNA could survive in either history. [The contact dates](NEANDWINDOW.md) add another source of uncertainty.

The team identified stretches of Neanderthal DNA in living people. For each stretch they counted matching variants against five reference genomes, kept the highest score and excluded ties. [Supplement, pp. 86–89, Fig. S48](https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/pnas.2534576123.sapp.pdf#page=89) gives the totals. Each comparison is a tract, and related tracts can recur across people. The five bars give no count of independent encounters.

| Reference | Approximate wins in thousands |
|---|---:|
| Vi33.19 | 347 |
| GN1 | 244 |
| Chag8 | 202 |
| D5 | 66 |
| D17 | 43 |

The paper describes roughly a fourfold difference. I get **5.44** comparing the western pair with the eastern pair, or **7.29** including Chag8 with the west. The latter also gives that side three chances to win. I could not reproduce four from either grouping. The text gives no explicit denominator for that comparison. The ordering is clear.

I read the transparency mask of the original 316 × 197 pixel plot, using the outer axis ticks for scale and the top edge across 13 central columns per bar. The labels and scale were checked visually. Allowing each height to vary independently by two pixels gives **4.84–6.17** for the pair comparison. These are reading sensitivities. They do not measure genetic sampling uncertainty.

## Remove Chag8 and keep all other scores fixed

Among the plotted tracts, every unique winner other than Chag8 must keep winning. Give all Chag8 wins to the eastern pair. This leaves about 591 thousand western wins against 311 thousand eastern wins. Even with the two-pixel perturbations the ratio stays above 1.77.

Now allow omitted ties back in. For parity the eastern pair needs about **280 thousand** extra wins, or **23.7%** of the enlarged total, if every omitted tract can become an eastern win. The minimum fraction ranges from 21.75% to 25.58% under the reading perturbations. This is a deliberately generous bound. Under strict scoring only a tie between Chag8 and one eastern winner can become a unique eastern win on removal. An eastern pair tied with each other would still tie. The figure does not show how many ties there were or who tied.

The bound assumes the same tract boundaries, variant set and four surviving scores. Running discovery again under a changed panel could alter all three.

## Why a fivefold lead is hard to translate into population history

Consider four hypothetical references with independent binomial match scores. Each western reference matches a marker with probability 0.80 and each eastern reference with probability 0.70. Hold these probabilities constant and vary how many markers can be scored per tract.

| Markers | Western / eastern unique wins | Count ties within one group as group wins |
|---:|---:|---:|
| 5 | 2.35 | 2.71 |
| 20 | 5.03 | 5.50 |
| 80 | 28.79 | 30.77 |

Equal match probabilities give a ratio of one throughout. Dropping ties can even **reduce** the lead. The calculation sums the exact score probabilities numerically. It illustrates how a modest difference compounds under winner selection. Real references share ancestry, markers are linked and tract lengths vary. These illustrative probabilities were not estimated from the paper.

For the Southwest Asian hub hypothesis, a more informative comparison would separate tracts by marker count and age of the sampled modern human, then measure how often a western lead is already present in the earliest genomes. A lead that grows through time could reflect differential survival or later mixing. A strong early lead would narrow the time available for that explanation. Neither outcome alone locates a coast or an inland hub.

## Reproduce

Run `sh replay_neandties.sh` here with curl, uv and Lean via elan. The [script](neandties.py) checks the source hash, reads the bars and evaluates all 32 corners of the error range. Each ratio is monotone in each height over this range. [Numerical report](neandties.txt) · [independent enumeration tests](test_neandties.py) · [Lean bounds](NeandTies.lean). Lean verifies the arithmetic conditional on the score bounds. No individual genomes were processed.
