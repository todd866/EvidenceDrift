# Who would stand by an old work partner?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published network data. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Work%20partners%20and%20allies).

[Did the same people come back together?](RETIES.md) Only 29 of 120 support nominations outside close kin recur at the last visit despite similar totals.

Imagine two households who have stopped taking a boat out together. A season passes in which neither depends on the other's catch. Then someone challenges one family's claim to a landing. Does the old crew still count for anything?

A useful comparison comes from an inland community. Across eight years in one Tsimane village in Bolivia, men sometimes named an old work partner as an ally after a survey in which they named him for neither purpose. **An older report still carries information about whom someone names later.** The evidence gets much weaker when we set aside every pair where the other man also reported a connection. Who remembers the relationship matters to the reconstruction.

## Three visits

[Redhead and von Rueden (2021)](https://doi.org/10.1017/ehs.2021.26) asked adult men who came to their aid in disputes. Separate questions about sharing food and helping with hunting, fishing and cultivation were combined into one measure, called work here. A nomination records one person's report. Most disputes were verbal. In 2014, when the researchers asked about physical fights, 12 of 87 conflicts had involved one at some stage. No particular ally can be assigned a fight from this analysis.

The authors describe severe flooding before the 2014 visit. Work nominations in the released matrices fell from 664 in 2009 to 260 in 2014 and recovered to 581 in 2017. Support nominations were steadier at 339, 310 and 344. Different people entered and left the surveys. Among **the same 56 men** present on all three network rosters, excluding close kin throughout, the corresponding work counts were 250, 50 and 149 and support counts were 120, 105 and 119. A flood, a change in whom people could see, a change in recall or how a question was asked could all matter. There is no comparable village followed through the same shock here.

I kept ordered pairs outside the study's close kin categories. The first man had never named the second as a supporter in either of the first two surveys and did not name him for work in 2014. How often did he name the second man as a supporter in 2017?

| Earlier work report | Named for support in 2017 | Rate |
|---|---:|---:|
| Named for work in 2009 only of the first two surveys | 13 / 182 | 7.14% |
| Named for work in neither | 50 / 2,388 | 2.09% |

The relative difference is large. **Most of the new nominations in these rows still came from the much larger pool with no earlier report.** With the roles reversed, 4 of 51 old support ties appeared as work ties after a gap, against 84 of 2,388 without that earlier support. Both sequences appear in the surveys. The small counts leave the magnitudes uncertain.

## Could a few popular people account for this?

Take two men and two potential helpers. Both men must be eligible to name either helper under the rules above. In 2009 each named a different one of those two for work and neither named both. Count later support nominations along those original pairings. Compare them with nominations after swapping which helper goes with whom. Each side gives exactly the same two men and the same two helpers one opportunity each.

| Additional exclusions | Sets of four | Original pairings | Swapped pairings | Difference after dropping any one person, range |
|---|---:|---:|---:|---:|
| None | 6,937 | 959 | 481 | +296 to +529 |
| Exclude earlier reverse support | 4,744 | 606 | 383 | +78 to +271 |
| Exclude either kind of earlier reverse report | 2,057 | 174 | 159 | −28 to +45 |
| Require active nominators | 2,487 | 309 | 179 | +53 to +167 |
| Active and exclude earlier reverse support | 1,510 | 162 | 140 | −35 to +56 |
| Active and exclude either earlier reverse report | 692 | 48 | 76 | −37 to −5 |

Reverse means that the potential helper named the first man in 2009 or 2014. Active means that the first man named at least one person on each full list at each visit. This leaves 36 possible nominators and retains all 56 possible helpers. Requiring a later nomination selects on the outcome and may introduce bias. It is a check on empty lists, not a preferred sample.

Each table entry counts **appearances**. A single nomination can enter many sets. The comparison cancels additive differences in how often a man nominates others or gets named. It weights relationships by how often a swap is possible. In the last row just four of 71 earlier work ties drew later support, against 26 of 1,289 comparisons. The raw rate still favours old partners while the matched count goes the other way. Even the direction depends on which relationships we compare and how much weight they get. The sets overlap heavily and supply no independent sample of thousands. The deletion range is a sensitivity check, not a confidence interval.

## Back to the coast

I would give more weight to a coast where some obligations survived interruptions in joint work. [A novice's best witnesses](SKIPPERS.md) could disperse and later become useful allies. The same history could run inland through hunting parties, kin by marriage and households displaced from a productive valley. A gap in use of a particular shore camp need tell us very little about whether a dispersed crew could reassemble.

There are competing explanations even for the modern pattern. Households might remain neighbours, share more distant relatives, remember a debt or independently prefer one another through all three visits. They might simply remember the same relationship differently. Excluding reverse reports removes some of the strongest relationships by construction. The reversal gives little reason to treat a one-sided report of an old job as sufficient evidence of a lasting obligation. It cannot establish that reciprocity caused the wider pattern.

For [facial protection and political life](../face/ESTEEM.md), an ally could deter an attack, speak at a meeting or join a fight. A history of dependable backing leaves open which of those happened. A society with few injuries could have had a formidable capacity to assemble allies. The Tsimane observations give a comparison for how to think about that possibility, with no claim of continuity to the Cape.

## Audit and reproduction

This is a new descriptive comparison alongside the paper's network models. In the [authors' network files](https://github.com/danielRedhead/coalition-conflict-status/tree/72657c1ba1aea412c71ad3035258bc3db453bead/1-inputs/networks) the three village 1 rosters have 77, 82 and 89 labels. I used these matrix sizes throughout, including where the methods give 83 and 90 for the later visits. I matched row and column labels across waves, dropped self nominations and excluded a pair if either direction ever indicated close kin (brothers, father and son or corresponding in-laws). Four directed kin entries in 2017 lack their reverse. Kin exclusions do not guarantee unrelatedness. Village 2 in 2008 supplies only a snapshot, with 105 of 233 support nominations also on the work list. The [source terms](https://github.com/danielRedhead/coalition-conflict-status/blob/72657c1ba1aea412c71ad3035258bc3db453bead/LICENSE.md) apply to the authors' data. Only aggregate results are reported here.

Run `sh replay_friends.sh` here with Python 3.10+, curl and Lean via elan. The [runner](replay_friends.sh) reads the pinned public matrices temporarily or accepts their directory in `FRIENDS_DATA`. It checks [all output](friends.txt), including adjacent waves and the reverse question, against [the calculation](friends.py). In the three-visit output 101 means named, absent, named. The two-visit rows use the two relevant rosters and kin lists only. [Tests](test_friends.py) enumerate matches independently from pairs of earlier nominations and check deletion counts on synthetic networks. [Lean](Friends.lean) checks additive cancellation and the two rate comparisons. It does not validate network coding, selection or historical inference.
