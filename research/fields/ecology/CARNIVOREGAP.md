# Which predators could have shared a landscape with early humans?

> **Working analysis · open for review.** AI-assisted reanalysis of published age intervals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Carnivore%20gaps). A locality crosswalk for the occurrence table would be especially useful.

**Nine of 28 large terrestrial carnivore labels recorded more than once in East Africa have a gap of at least half a million years between records, even after giving each fossil its full dating interval.** Seven of 18 repeated small terrestrial labels do too. The same label turns up on both sides. A population could have stayed, left and returned, or been replaced by another population classified under the same name.

Consider a river corridor where several groups can hunt, but only one has secure sleeping sites. Large carnivores could raise the value of joining that group. Shared watch and fire could then give people access to more prey and change where carnivores feed. The animals themselves might still be common across the region while becoming scarce at those camps. A group excluded from the camps would experience a different landscape. Regional survival, local danger and bargaining over shelter can therefore move in different directions.

## How much changes if we fill the gaps?

I compared two ways of reading [Faurby and colleagues’ East African compilation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7079157/). The first counts direct fossil support. The second assumes continuous regional presence between the earliest and latest records under each label. These examples use closed windows in millions of years ago. A record exactly on a boundary can contribute to both adjacent windows.

| Window | Land carnivores | Direct evidence guaranteed | Direct evidence possible, including guaranteed | Guaranteed overlap with continuous ranges | No possible direct record but flanked on both sides |
|---|---|---:|---:|---:|---:|
| 2.25–2.50 | Large | 5 | 9 | 11 | 4 |
| 2.25–2.50 | Small | 1 | 2 | 6 | 4 |
| 2.00–2.25 | Large | 0 | 14 | 9 | 0 |
| 1.75–2.00 | Large | 11 | 17 | 12 | 0 |

At 2.00–2.25 Ma a strict count gives zero large labels. Eleven appear guaranteed in the next younger window. With continuity the same comparison is nine to twelve. Much of the apparent jump depends on the way we count. Even twelve overlaps spread across a quarter million years could involve different places and generations. None of these counts measures simultaneous encounters, abundance or the number of apex predators.

For each label, a fossil interval entirely inside a window guarantees a direct record. Any intersection makes one possible. For continuous ranges, the youngest upper age bound must be at or below the window's older edge and the oldest lower bound at or above its younger edge. These two witnesses can be different fossils. I allow all dates within the published bounds, ignoring possible shared dating constraints. For gaps I merge overlapping age intervals and measure the widest internal blank. Single records cannot show an internal gap. The size classes have different fractions of repeated labels, so comparing the gap fractions as extinction rates would mislead.

## What falls within the last two million years?

Of 29 large terrestrial labels marked extinct, 14 have a record securely within two million years and two more might. If each represents a distinct extinct lineage and the ages are correct, **14 to 29** could have gone extinct within that time. The remaining 13 have only older records, which leave their later survival open. For small terrestrial labels the analogous bounds are 13 to 39. Five of six small terrestrial labels marked living lack even a possible record at or younger than 1.50 Ma, against zero of three large ones. These tiny groups give a warning about extrapolating across sizes.

The authors already model incomplete preservation with varying sampling rates. This check exposes what their raw dates constrain before modelling. Their younger rate boundary is 0.99 Ma, while one occurrence spans 1.00–0.90 Ma. The compilation cannot map predator pressure around 100,000 years ago. For that period the [Atlantic cave deposits](CAVEUSE.md) give more local evidence. Human competition could have contributed to losses while vegetation and [prey availability](GIANTPREY.md) altered both human and carnivore ranges. Neither continuity nor gaps assign a human share of losses. See [the fitted environmental and hominin comparisons](HABITAT.md).

## Reproduce

Run `sh research/fields/ecology/replay_carnivoregap.sh` with Python 3, curl and Lean 4.36.0 via elan. The [script](carnivoregap.py) checks SHA-256 digests and compares all S2 cell text between the [article supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7079157.1/ELE-23-537-s001.docx) and [Zenodo copy](https://zenodo.org/records/3521578). If Zenodo rate limits requests, set S2_ZENODO to the path of its downloaded Supplementary tables.docx. Both copies agree.

After removing punctuation and spaces and folding case, the checklist has 89 rows and 88 labels, with Mustelidae indet C repeated. The 279 occurrence rows have 89 labels, including Mungos minutus only in the occurrence list. I retained all occurrence labels. The difference concerns small carnivores. This does not establish which rows entered the published fit.

[Full counts](carnivoregap.txt) · [Tests enumerating dates for 3,375 interval triples](test_carnivoregap.py) · [Lean proof of conditional overlap and loss ordering](CarnivoreGap.lean) · [Replay](replay_carnivoregap.sh). The proof assumes continuity explicitly. It establishes no biological persistence.
