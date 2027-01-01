# Can we recognise a repeated way of threading shells?

> **Working reconstruction · open for review.** AI-assisted reanalysis of an archaeological inventory. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Shell%20attachment).

**The Moroccan shells give better evidence of repeated contact with particular surfaces than of two identifiable ways of threading a strand.** The most geographically dispersed combination appears in four excavation squares. Requiring the additional edge smoothing described by the investigators leaves two shells in one subunit. The other combination appears on two shells just 13 cm apart, one of which also meets the first rule.

For a history of learning on the coast around [100,000 years ago](MNASRA.md), I would keep several stages in view. Someone collected shells, someone may have strung them, and people could have worn, repaired or passed them on. A single travelling ornament can carry evidence of all those activities. Establishing that different groups copied a technique requires a stronger link between wear, attachment and independent episodes of deposition.

## Reading the proposed arrangements

The [El Mnasra study](https://doi.org/10.1371/journal.pone.0338785) draws on [experiments and clustered shells at Blombos](https://pubmed.ncbi.nlm.nih.gov/23498114/) to suggest alternating orientations and a common orientation along a cord. I translated the descriptions into two deliberately broad checks on the [workbook](https://doi.org/10.1371/journal.pone.0338785.s007).

* **A** requires facets on the lip and parietal wall. A stricter reading also requires recorded smoothing of the perforation edge.
* **B** requires dorsal and ventral facets. The columns cannot confirm the exact dorsal apex and central ventral positions described in the paper. Neither rule directly observes how the shell hung.

I used positive facet scores at each of six locations. The workbook flags 50 of 272 shells in the focal taxon, whereas the paper discusses 47. Three flat type j shells have identical scores of two at all six locations. Their inclusion accounts numerically for the difference between 50 and 47 if removed, but the reason for the count difference is unresolved. The authors discuss flat shells separately as possible sewn decoration.

| Shells with facets | Shells | A | B | Both |
|---|---:|---:|---:|---:|
| All workbook flags | 50 | 7 | 6 | 4 |
| Flat forms alone | 4 | 3 | 3 | 3 |
| Perforation types d, g and h | 42 | 4 | 2 | 1 |
| Same, with smoothing required for A | 42 | 2 | 2 | 1 |
| Same, requiring every counted facet to score at least two, no smoothing rule | 42 | 1 | 0 | 0 |

The main comparison uses the three perforation categories with recorded facets after separating flat forms and shells without a dorsal hole. Restricting further to d and g gives the same counts. Among the 42, only four surface fields have any entries. One shell has all four. It necessarily meets both broad rules. The six rule hits belong to five shells.

## How far apart were they?

The four A shells occupy four squares across subunits 8a and 8b. Their closest pair is 0.95 m apart and the widest separation is 3.57 m in three dimensions. The two with recorded edge smoothing are both in 8b, 1.12 m apart. Both B shells are in the same square in 8b, 0.129 m apart. The paper describes runoff, interlocking deposits and disturbance. A distance between finds cannot establish independent owners, dates or strands. Conversely a pair found close together could have been worn separately.

## How unusual is the repetition?

Of the 42 shells, 31 have only one location marked, six have two, four have three and one has four. Lip marks occur on 34 shells, including those with other marks. To allow for how often each surface is marked and how extensively each shell is worn, I counted every binary table with the same totals for each shell and each surface. Each labelled table receives equal weight. This mechanical comparison has no model of cord movement or of the probability of detecting a mark.

| What stays fixed in addition to those totals | Expected A | Expected B | Chance some exact three-location pattern repeats at least three times |
|---|---:|---:|---:|
| Nothing further | 4.12 | 3.25 | 29.9% |
| Totals within each hole type | 3.11 | 3.80 | 48.3% |
| Totals within each excavation square, 41 positioned shells | 4.42 | 2.47 | 17.6% |

All four A shells also carry a dorsal facet. Three have exactly that trio. The fourth is the unavoidable four-location shell. If we single out lip, wall and dorsal marks, four or more such co-occurrences arise in 6.4% of pooled tables and 1.4% when matching by hole type. I noticed the trio after inspecting the inventory. Asking whether **any** trio recurs on three of the four shells with exactly three marks gives the much larger percentages above. A particular attachment method might itself affect the number of marks. Fixing that number deliberately sets this evidence aside.

For a sharper historical comparison I would look for the same combination in separated clusters with known shell orientation, alongside experiments that reproduce the [effects of shape and abrasion](WORNSIZE.md). A common repertoire could spread through visiting relatives, exchange or specialist makers. These data give little leverage for choosing among those histories.

Run `sh research/fields/ecology/replay_beadjoins.sh` from the repository root. The [replay](replay_beadjoins.sh) uses the [pinned reader](mnasra.py). The [calculation](beadjoins.py) enumerates multiple-mark rows and counts remaining single-mark assignments by a multinomial coefficient. [Output](beadjoins.txt) includes exact table counts and upper tails for A, B and A with a dorsal facet (indices 0, 1 and 3). Grouping columns 21, 22, 16 and 2 mean hole type, smoothing present, surface condition and square. [Tests](test_beadjoins.py) compare counts against direct enumeration on small tables. [Lean](BeadJoins.lean) checks the forced overlap and distinct-shell arithmetic conditional on the counts.
