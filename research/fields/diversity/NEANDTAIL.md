# The best DNA matches challenge our explanation for the poorest ones

> **Working figure audit and simulation · open for review.** AI-assisted reconstruction of an archived preprint histogram. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Chagyrskaya%20histogram%20upper%20tail). The underlying counts per bin and the segment selection for Figure 2D would be especially useful.

[How does ancestry change between occupations of Bacho Kiro?](NEANDSITES.md)

**Our earlier six-or-60 trial model predicts too many perfect matches and too few nearly perfect ones.** It could imitate the unusual low matches in early modern humans. It struggles to explain both ends of the same distribution. A continuous model with varying precision still fits some of the time.

The historical question is whether the early people sampled at Bacho Kiro and Oase carried traces of encounters with a different Neanderthal population. Their captured DNA contains some stretches with relatively few matches to the Chagyrskaya Neanderthal. We [previously tested](NEANDMIX.md) whether a single underlying match probability could produce this pattern if some stretches carried very little information.

## An additional constraint from the chart

In [Iasi et al., preprint Figure 2D, page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/PMC11118355.1.pdf#page=6), the earliest group has several visible red bars near 0.90–0.96 and a very short bar against the right edge. The vertical axis measures density. To translate a bar into the equivalent count for 228 segments, multiply its height in density units by its width in match units and by 228.

* The tick spacing gives 12.4 pixels per unit of density. Three visible red bars measure 15, 11 and 15 pixels high. Their spacing suggests a width of about 3 pixels over a horizontal span of about 210 pixels per unit. That gives roughly 11 segments across these three bars.
* The last visible mark is 3–4 pixels high, equivalent to about one segment. Its colour and exact bin limits are hard to read at the panel boundary. A bin there could include matches below one.
* Allowing two pixels of height error per bar, widths from 0.012 to 0.016 and 12–13 pixels per density unit gives between 6 and 15 equivalent segments for the three bars and fewer than two for the last.

These are readings from a raster with overlapping series. I could not verify that Figure 2D uses exactly the 228 nonoverlapping captured segments in [preprint Table S14](https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-2.xlsx). A clipped endpoint, different normalisation or a different sample would change the comparison. The following screens are deliberately approximate and were chosen after looking at the figure.

## Challenge each model in the same way

Each row uses 2,000 simulated datasets of 228 rates. The first screen requires the reported likelihood gain, lower component weight and separation of means to be reached or exceeded together. The broad screen also requires 6–23 rates between 0.895 inclusive and 0.97 exclusive, with at most three at or above 0.98. The tighter screen uses 9–18 in that band and at most one at or above 0.98.

| Rate model | First screen | Broad | Tighter |
|---|---:|---:|---:|
| Binomial, 16 or 17 trials | 0 | 0 | 0 |
| Binomial, 10 or 60 | 7 | 0 | 0 |
| Binomial, 6 or 60 | 128 | 0 | 0 |
| Binomial, 4 or 120 | 232 | 0 | 0 |
| Continuous, precision 16 or 17 | 0 | 0 | 0 |
| Continuous, 10 or 60 | 103 | 83 | 29 |
| Continuous, 6 or 60 | 226 | 134 | 23 |
| Continuous, 4 or 120 | 213 | 19 | 0 |
| Published two-normal fit as a control | 343 | 335 | 194 |

The six-trial observations explain the discrete model's failure. Five out of six already falls below 0.895. The next possible value is one. Across both trial counts we expect only 1.14 segments in the middle band and 13.88 perfect matches. The probability of at most three perfect matches alone is about 0.00040, conditional on that simulation. Even ignoring the middle band, none of the 128 first-screen successes has so few perfect matches.

The continuous six-or-60 model expects 15.73 in the middle band and 3.45 at or above 0.98. It allows averaging to spread rates between the discrete steps. The control expects 15.79 and 0.83 respectively. It was fitted to the original data and enjoys that advantage. These frequencies measure performance on selected summaries. They cannot assign probabilities to historical encounters.

## What survives

I would give less weight to the simple explanation that a handful of independent marker calls created the entire signal. Uneven precision remains possible. The [original code](https://github.com/LeonardoIasi/Neandertal-ancestry-through-time/blob/c40fef4b488cc17ddf689e9a7841270b4f5b5be6/run_Admixfrog/Phylogenetic_fragment_analysis/Diagnostic_matching.R#L275-L284) averages repeated draws from reads. A continuous approximation can capture some smoothing, but actual draw probabilities and linkage matter. A fitted second component could reflect encounters, variation between sites or other measurement differences. These summaries alone cannot locate a meeting place or count the Neanderthal communities involved.

## Reproduction

Run `sh replay_neandtail.sh` here with curl, uv and Lean via elan. The [analysis](neandtail.py) checks the PDF and workbook hashes and reads pixel heights at visually identified positions. It repeats the earlier discrete draws and uses the same [mixture fitting procedure](neandmix.py). Continuous rates use beta distributions with common mean p and variance p(1−p)/n before truncation, where n indexes precision. For each pair we solve for p and the mixing fraction to reproduce the single-normal mean and variance after the 0.3 cutoff and rounding to 0.001. The fitted control uses the two published normal components jointly conditioned on 0.3–1 and rounded the same way. All comparisons use the upper-component variance update. No first-screen successes reached the iteration cap.

[Report including 15 or 80 and alternate cutoffs](neandtail.txt) · [tests](test_neandtail.py) · [Lean checks of the conditional area arithmetic](NeandTail.lean). This uses the archived preprint. The final workbook and raw segment file remain unverified.
