# Do fossils with ear canal growths have less projecting brows?

[Who got wet when the whole settlement ate fish?](WETEARS.md)

> **Working note · open for review.** AI-assisted comparison of published measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20ear%20links). The small overlap and specimen matches need independent review.

[What do the leg bones of Minatogawa I and IV add?](MINATO.md)

**The three positives have lower brow scores on average, but the apparent comparison rests heavily on geography.** Among 13 linked early modern humans, all three positives come from the eastern Eurasian paper. Two are from Minatogawa. All are grade 1, the mildest positive grade. Only one eastern fossil with a brow score supplies a negative comparison. None of the linked western fossils supplies a positive one.

This is a way to ask whether signs of repeated water exposure and facial gracility occur in the same remains. The ear growth is a response acquired during life. Neither swimming ability nor an inherited adaptation can be read directly from it. The brow index combines arch and midline projection relative to forehead breadth. It leaves out [the eye's position relative to bone](../face/RIMDEPTH.md).

## What can be compared?

I matched named early modern humans with a brow index in [Table 1 of the craniofacial comparison](https://doi.org/10.1086/677209) to the [western S1 table, pages 3–5](https://doi.org/10.1371/journal.pone.0220464.s001) and [eastern S1 text, page 3](https://doi.org/10.1371/journal.pone.0189390.s001). I used the highest recorded ear grade for each cranium. Nine of 22 scored brows had no match in this crosswalk. Missing entries stay separate from grade zero.

| Comparison | Positive | Grade zero | Pairs in which the positive has a lower brow score |
|---|---:|---:|---:|
| All matches | 3 | 10 | 20 of 30 |
| Later group only | 3 | 7 | 14 of 21 |
| Eastern study | 3 | 1 | 3 of 3 |
| Western study | 0 | 9 | No pairs |
| Both ears scored | 2 | 5 | 8 of 10 |
| Omit Minatogawa | 1 | 10 | 7 of 10 |

The mean index was 90.27 for positives and 115.04 for negatives. Restricting the comparison to the paper's later group leaves the positives unchanged and lowers the negative mean to 105.73. The pair counts repeatedly use the same fossils. Of 30 comparisons, **27 cross studies**. In the eastern subset the only negative has the highest index. That happens in one of four assignments of a single negative. In the pooled set, 67 of 286 assignments of three positives give at least 20 lower-score pairs. These are counts of possible label arrangements. They do not establish that the assignments are equally likely given age, site, preservation and scoring method.

The three earlier links are Qafzeh 6, Qafzeh 9 and Skhul 5. The later western links are Brno 2, Chancelade 1, Cro-Magnon 1, Mladeč 5, Oberkassel 1 and Ohalo II H2. The last is linked as [Ohalo 2](https://pubmed.ncbi.nlm.nih.gov/32485536/). Omitting it leaves 17 of 27 pairs. The eastern links are Liujiang 1, Minatogawa 1 and 4, and Zhoukoudian Upper Cave 101. This comparison does not pool Neanderthals into the early modern sample. Their [separate ear count](README.md) cannot substitute for measurements on these same crania.

## How easily could the direction change?

* Requiring both ears to be positive leaves one positive among seven bilaterally scored crania. A threshold of grade 2 or higher leaves none of the 13.
* Five recorded negatives have only one side scored. Letting those unobserved ears be positive or negative gives 32 possible assignments. The fraction of pairs with lower scores among positives ranges from 47.5% to 85.7%. Two additional positives in selected high-scoring positions suffice to reverse the direction.
* Separately, retain all observed scores and vary only the nine unlinked grades. Across 512 assignments the fraction ranges from 32.5% to 86.1%. These extremes measure sensitivity to missing observations. They are not estimates of hidden disease.

## Could an inland group leave a similar trace?

A [white-water kayaking study](https://pubmed.ncbi.nlm.nih.gov/18603582/) enrolled 92 kayakers and 65 controls. The reported percentages reconstruct to 107 positive ears of 154 examined versus two of 115. Counting ears twice can distort a person-level comparison. Even if all possible positives cluster in pairs among kayakers, at least 54 of 92 were affected. Even if the two positive control ears belonged to different people and all 15 unexamined control ears added separate cases, at most 17 of 65 controls were affected. The gap exceeds 32 percentage points under those assumptions. These are sample bounds and do not adjust for volunteer selection, age or sex.

A [second white-water study](https://pubmed.ncbi.nlm.nih.gov/20066729/) reported growths in 482 of 611 kayakers, with 78 reaching at least 75% obstruction. Grading and observation differ from fossil scoring. The important historical alternative is repeated inland immersion. A river corridor could expose ears to water and connect groups without any marine travel. Conversely, [coastal shell gathering](../ecology/BRAVA.md) need not immerse the ear. Neither growths nor their absence can locate a lost coastline.

## Reproduction

[Code](browear.py) · [Output](browear.txt) · [Tests](test_browear.py) · [Conditional Lean checks](BrowEar.lean). The script checks the hashes of both supplements, extracts grades and verifies the kayaking inputs against the abstract. It uses a manual ordering of the 22 nonmissing brow indices and aggregate sums from [Table 1](https://www.researchgate.net/publication/271799237_Craniofacial_Feminization_Social_Tolerance_and_the_Origins_of_Behavioral_Modernity). In tenths, the linked earlier western, later western and eastern sums are 4,103, 6,352 and 3,757. The positive sum is 2,708. To check a separate Table 1 transcription, pass a tab-separated file with site, specimen and brow columns as the optional argument. Use the site abbreviations in check_table and a dot for missing values. The default run checks the ear tables and calculations while taking the brow ordering and sums as inputs.

```sh
uv run --python 3.13 --with pymupdf==1.28.2 python browear.py > /tmp/browear.out
diff -u browear.txt /tmp/browear.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_browear
lean +leanprover/lean4:v4.36.0 BrowEar.lean
```
