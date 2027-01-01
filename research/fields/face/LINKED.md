# Did the arch over the eye itself change in the fossil comparison?

[Which face would we give the people who brought shells inland?](CONTEMPORARIES.md)

[Can the rest of the face predict the fossil brow?](BRIDGE.md)

[Arch projection and sinus volume in eight fossils](PNEUMA.md)

> **Working note · open for review.** AI-assisted reanalysis of archived measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fossil%20brow%20crosswalk). Independent review of the specimen links and restoration histories would be particularly useful.

[Measurements of rim position relative to the eye](RIMDEPTH.md)

**The arch over the left eye averaged 13 mm in three earlier fossils and 8 mm in four later ones.** These seven named fossils have counterparts in both a published comparison of early modern humans and a craniometric archive. The archive separates the arch from the prominence between the eyes. Both contribute to the difference. The arch alone was larger in 11 of the 12 early versus late pairings and tied in one.

This makes the arch worth including in a [mechanical account of protection](LOBES.md). There is an important distance still to measure. The arch measurement describes how far bone projects from a line across the forehead. Protection in the model depends on how far that bone stands in front of the eye along the path of a blow. Moving the eye, the reference line or the entire forehead could separate these quantities. A 5 mm difference in the archive cannot be entered as a 5 mm forward shift in the simulation.

## Which fossils?

[Table 1 and Figure 2 of the 2014 comparison](https://doi.org/10.1086/677209) divide the specimens at 80,000 years ago. I retain those assignments for this comparison. The table gives a combined score for nine earlier and 13 later entries. The following crosswalk uses archaeological designations in the [William W. Howells Craniometric Data Set, University of Tennessee](https://volweb.utk.edu/~auerbach/HOWL.htm), specifically the separate test file.

| Published group | Candidate matches and provenance in the archive |
|---|---|
| Earlier | Jebel Irhoud 1 (cast), Skhul V (original or test cast), Qafzeh 6 (original, with a restoration note) |
| Later | Cro Magnon 1 (smoothed restoration), Předmostí 3 (III), Chancelade 1 and Zhoukoudian 101 (Upper Cave). All four entries refer to casts. |

The archive labels Chancelade without the numeral. The crosswalk assumes that this refers to Chancelade 1. Removing that link falls within the omission checks below. I omitted ambiguous near matches such as Mladeč 1 when the scored entries were 5 and 6. This is a targeted comparison of seven candidate links. It does not establish that both studies used the same casts or reconstructions.

## Separate measurements tell a consistent story within this subset

The combined score is 1,000 times the sum of arch (SOS) and midline (GLS) projections divided by maximum frontal breadth (XFB). The last three rows average ratios calculated separately on each specimen. The main calculation includes the Skhul V original once.

| Howells measure | Earlier | Later | Difference |
|---|---:|---:|---:|
| Arch in mm | 13.00 | 8.00 | 5.00 |
| Midline in mm | 8.67 | 5.50 | 3.17 |
| Frontal breadth in mm | 121.33 | 126.50 | −5.17 |
| Arch contribution | 107.55 | 63.34 | 44.21 |
| Midline contribution | 71.75 | 43.52 | 28.23 |
| Combined score | 179.30 | 106.85 | 72.45 |

The arch accounts for about 61% of the difference in this index. The earlier group also has a smaller mean denominator. Both raw projections still differ before scaling. Replacing the Skhul V original with its cast leaves the arch gap at 5 mm and increases the combined gap to 75.95 points. This one substitution says little about systematic restoration differences across the two periods.

**The printed scores differ from the archive reconstruction.** For these same seven designations, the paper gives means of 164.60 and 97.475, a gap of 67.125. The full published groups average 149.0 and 99.9. The linked subset already shows a larger gap before switching measurement sources. The archive measurements cannot be treated as the missing components of the paper's exact scores. Observer, reconstruction and measurement differences remain unresolved.

## How fragile is the contrast?

* Omitting any one specimen leaves a raw arch difference of 4.00 to 6.50 mm. Omitting one from each period leaves 3.33 to 7.17 mm. These comparisons test dependence on single specimens. They preserve geographic and preservation differences.
* Only two of the 35 ways to assign three of the seven specimens to the first group give an absolute arch difference at least as large. Swapping the tied pair preserves the difference. The 12 pairings reuse the same seven specimens. Neither the assignments nor the pairings represent independent samples from ancient populations.
* The earlier links come from North Africa and the Levant, the later ones from Europe and East Asia. No local time series connects them. A geographical difference, changes in development, selection on display and changes in impact exposure all remain possible. There is no comparison of coastal and inland residents here.

## How much information does the combined score lose?

In the separate Howells main file of 2,524 crania, 653 unordered pairs share collection label, recorded sex, frontal breadth and summed projection. Despite exactly equal scores, 351 pairs differ in arch projection, including 50 by at least 2 mm. The largest difference is 3 mm. Whole millimetre recording contributes to the ties. Sex was estimated from the skull.

Large score differences still carry information. Selecting main-file scores within ten points of the two published full-group means gives 14 high and 472 low observations. In the 289 high versus low pairings sharing collection and recorded sex, 262 higher scores have a larger arch, 23 tie and four have a smaller arch. The [sensitivity output](archshare.txt) varies the window and matching criteria. The reported limits take the smallest and largest possible mean differences from nine high and 13 low entries without reuse within a selection. These windows concentrate observations near the means and omit the fossil groups' wide dispersion. They illustrate the measurement problem and supply no estimate of missing fossil anatomy.

## Reproduction

[Comparison code](linked.py) · [Results](linked.txt) · [Main archive analysis](archshare.py) · [Tests](test_linked.py) · [Lean checks](Linked.lean)

The scripts check SHA-256 digests, compare the selected measurements across the archive's CSV and XLS releases in memory and emit aggregates. Both formats carry the same underlying observations. The paper comparison uses the sums of the printed Table 1 scores in tenths, 4,938 and 3,899. Lean checks the deletion inequality, tied swap and component exchange conditional on their inputs. The scripts calculate the numerical contrasts with exact fractions before rounding.

```sh
python3 archshare.py > /tmp/archshare.out
diff -u archshare.txt /tmp/archshare.out
uv run --python 3.13 --with xlrd==2.0.2 python linked.py > /tmp/linked.out
diff -u linked.txt /tmp/linked.out
python3 -m unittest test_linked
lean +leanprover/lean4:v4.36.0 Linked.lean
```
