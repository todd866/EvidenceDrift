# What travelled inland with the shells at Qafzeh?

[Which ways of wearing a shell leave a visible trace?](SHELLWEAR.md)

[Did the people who brought shells inland bury their dead with them?](TERRACE.md)

[How much can the excavated part of a cave change the story?](PANGA.md)

> **Working note · open for review.** AI-assisted comparison of three published tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Qafzeh%20shells). The meaning of a perforation and the comparability of the beach samples matter here.

[What did a shared style mean across Africa?](BEADS.md)

[How does this compare with preserved three-ply cord?](MARAS.md)

**The strongest evidence for string comes from five shells carried inland, across three Qafzeh layers.** The evidence for dating the invention of string is much weaker. The earlier comparison site has just three stratified valves of the same kind. The two with recorded heights are smaller than every measured Qafzeh example.

## What might an inland household have been doing?

The [original excavation report](https://doi.org/10.1016/j.jhevol.2008.10.005) estimates a journey of roughly 45–50 km to the contemporary Mediterranean shore in its discussion on p. 312. It also reports ochre sources about 8–60 km away and no accompanying evidence there for other marine foods. The shore distance depends on sea level and chronology. The [later wear study](https://doi.org/10.1371/journal.pone.0234924) discusses ages of 92 ± 5 thousand years and around 120 thousand years for Qafzeh.

I would reconstruct a link to the beach that could outlast a single hunting trip. A household might return with shells on clothing, receive a strand from visitors or acquire loose shells and string them inland. A portable display could communicate affiliation far from the coast. If passage depended on hosts, the relationship with the people controlling a route could matter more than distance. The wear cannot identify a host, an exchange, a rule of ownership or the place where someone learned to make cord.

This gives an inland community an active role even in a history where many coastal sites have disappeared. It also leaves open an inland origin for the practice. [Hides at another site](HIDES.md) make clothing worth considering, though no garment connects those finds to these shells.

## Joining the two Qafzeh studies

I matched the [2009 Table 1](https://in-africa.org/wp-content/uploads/2012/12/Bar-Yosef-Mayer-et-al-2009-JHE-shells-and-ochre-in-Middle-Pal-Qafzeh.pdf#page=5) and [2020 Table 1](https://doi.org/10.1371/journal.pone.0234924.t001) by catalogue number, original figure number and layer. The same shells appear in both papers.

| Layer | Valves with natural holes near the hinge | Later wear assessments |
|---|---:|---:|
| XXI | 4 | 2 |
| XXII | 1 | 1 |
| XXIV | 2 | 2 |

Seven of ten catalogue entries have an assessable hole region. The remaining fragments cannot serve as hole-free controls. All five selected for the later analysis had wear consistent with suspension on fibre. Four of those five had both colouring traces and indications of contact with another shell. Only two of the four had colour residue recorded in that table. The other two valves from XXI, numbers 73 and 119, lack later scores. The observed wear does not establish that all seven hung together. Separate layers make a single reconstructed necklace particularly speculative.

The inference improved when the later investigators compared microscopic traces with experimental wear. They acknowledge that natural abrasion can also produce the notches discussed in 2009. The selected five are among the best preserved. Their agreement cannot give the sensitivity or false positive rate of the wear diagnosis.

## What counts as a hole?

At Misliya, dated in the later study to about 240–160 thousand years ago, the main text describes four *Glycymeris* valves as unperforated. [Supplementary Table S1 and text](https://doi.org/10.1371/journal.pone.0234924.s001) describe a 0.46 mm hole in the Unit 4 specimen and judge it too small to string. A fourth valve came from the surface. The six measured Qafzeh holes range from 3.32 to 6.55 mm. The seventh lacks a diameter, and damage or enlargement complicates estimates of the original openings.

The two definitions answer different questions. Counting every opening asks about abrasion and selection. Excluding the tiny opening is closer to the study's interpretation of possible use. No minimum cord diameter was established. The following sensitivity check keeps all seven Qafzeh holes under either coding.

| Misliya subset | Count tiny hole | Misliya with holes | One-sided exact tail against 7/7 |
|---|---|---:|---:|
| All | No | 0/4 | 1/330 |
| All | Yes | 1/4 | 4/165 |
| Stratified | No | 0/3 | 1/120 |
| Stratified | Yes | 1/3 | 1/15 |

These are fixed-margin probabilities under random reassignment of site labels to individual valves. With only three stratified comparators the conventional 0.05 decision changes with the coding. **I would not use any of the four values to date a technological transition.** The shells differ in size, chronology, beach conditions and preservation. A single collection trip could also supply several valves.

Five recorded Qafzeh heights span 24.06–43.09 mm. The stratified Misliya measurements are 12.18 and 15.84 mm. All ten measurable pairings point the same way, but only ten of 21 possible pairings have both measurements. Including the 25.49 mm surface shell gives 14 of 15. These comparisons reuse shells. A change in the size or abrasion of available beach shells could change hole frequencies even with unchanged technology.

The earlier paper reports a modern beach reference of 41.5% naturally perforated. Holding that rate fixed gives a probability of 0.00212 for seven independent draws all with holes. If shells within each represented layer instead perfectly shared a hole outcome and the three layers were independent, the probability would be 0.07147. These are illustrative extremes. Neither the number of collecting events nor the ancient beach proportion is known. A useful comparator would record size, abrasion and hole diameter together for shells available to collect at each shore.

## Reproduce

Run from this directory. The [script](qafzeh.py) downloads the three published inputs into a temporary directory, verifies SHA-256 digests and extracts the rows. [Output](qafzeh.txt) contains the cross-checks. [Tests](test_qafzeh.py) enumerate the assignments independently. [Lean](Qafzeh.lean) checks the conditional size gap, missing-pair threshold and exact-tail inequalities. It cannot verify the classifications or independence assumptions.

```sh
set -eu
uv run --python 3.13 --with pymupdf==1.28.2 python qafzeh.py > /tmp/qafzeh.out
diff -u qafzeh.txt /tmp/qafzeh.out
python3 -m unittest test_qafzeh
lean +leanprover/lean4:v4.36.0 Qafzeh.lean
```
