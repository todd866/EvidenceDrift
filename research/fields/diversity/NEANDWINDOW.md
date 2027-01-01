# Can a Neanderthal who lived during the proposed contact period resolve its duration?

> **Working source audit and simulation · open for review.** AI-assisted comparison of published genome summaries and synthetic ancestry counts. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Denisova%2017%20timing). A calibration of segment detection by length in each population would help most.

[How robust is the western Neanderthal lead in living genomes?](NEANDTIES.md)

**Denisova 17 lived close enough in time to make early contact easier to detect, provided his ancestors took part.** That last condition matters. In a model where the later contact affected only the ancestors of western Neanderthals, an eastern genome can have exactly the right date and provide no information about the duration of that contact.

[Massilani and colleagues](https://doi.org/10.1073/pnas.2534576123) report a roughly 37-fold coverage genome from Denisova Cave. Their D17 belongs with the older eastern Neanderthal D5 from the same cave. A later Neanderthal from nearby Chagyrskaya is genetically closer to western Neanderthals. Geographic proximity through time can therefore be a poor guide to which population carried a signal.

This changes what to look for in a reconstruction of movement out of Africa. A community repeatedly meeting modern humans near the Levant could leave a signal in a later Siberian population without much contact with the earlier inhabitants of Siberia. The genetic results leave the meeting place open.

## What was observed?

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13037865.1/pnas.2534576123.sapp.pdf#page=86) reports putative modern human ancestry. The authors associate it with much older gene flow around 200,000 years ago. The later 120,000–100,000-year episode considered [in our previous simulation](NEANDSPAN.md) is a separate hypothesis.

| Measure | D17 | D5 |
|---|---:|---:|
| Age in thousands of years, ± two standard deviations | 110 ± 10 | 118 ± 10 |
| Overall estimate across maps, Table S32 | 3.3% | 3.6–3.7% |
| Candidate segments at the 0.2 cM cutoff, penalty 0.25, Table S33 | 2–3 | 0–2 |
| Same cutoff, penalty 0.4 | 6–8 | 9–12 |
| Longest displayed candidate, Figure S47 | 0.480 cM | 0.595 cM |

A centimorgan (cM) measures genetic distance. The two maps give similar overall proportions but the long-segment counts depend on settings. Figure S47 shows the five longest candidates per genome. The authors describe sustained read support along only one of those five in each genome. We read the two maxima visually and do not assume the figure describes every map and penalty combination. As a cross-check, the six D17 calls with mean 0.25 cM on the AA map cannot include a segment longer than 0.53 cM if the mean was rounded to the nearest 0.01 and each is at least 0.2.

## A genome in the middle of contact

Compare three hypothetical histories with a total later contribution of 0.5%. One spreads it uniformly from 120 to 100 thousand years ago. Another splits it equally between 115.77 and 104.23 thousand years ago. The third uses a single burst. Only contributions preceding the sampled individual can appear in that genome. At exactly 110 thousand years, half the eventual contribution has occurred under both the steady and two-burst histories. A burst at 109 thousand years is still in the future.

![Predicted segment counts and optimal accuracy for a known sample date. The shaded interval shows the proposed period of contact, and dotted lines show the two genome age estimates.](neandwindow.png)

Counting segments at least 0.2 cM long would distinguish steady contact from a burst at 109 thousand years with **98.9% accuracy** in this exact-age example. Allowing a different burst date changes the answer. At 111.7 thousand years the predicted counts nearly coincide and accuracy falls to **50.01%**. Splitting the count into 0.2–0.6 and ≥0.6 cM restores 90.3% accuracy against that same burst. We chose the extra threshold for exploration. We did not refit the burst date to both bins.

| Sample age assumption | Steady vs two bursts, one count | Steady vs two bursts, two bins |
|---|---:|---:|
| Exactly 80 thousand years | 50.1% | — |
| Exactly 110 thousand years | 64.3% | 64.6% |
| D17 age uncertainty | 56.8% | 61.8% |
| D5 age uncertainty | 55.0% | 63.3% |
| D17 uncertainty, quarter of later ancestry reaches the lineage | 50.9% | 52.1% |

Each comparison assumes equal prior chances and known model parameters. Accuracy describes repeated hypothetical samples. It gives no posterior probability for a particular fossil. A single shared sample age governs both bins.

## What would the absence of a very long segment mean?

In the steady scenario with full exposure and perfect detection, an individual aged exactly 110 thousand years has an expected 7.21 segments of at least 0.6 cM. The probability of seeing zero is about **0.074%**. Averaging over the D17 dating uncertainty increases it to **6.1%**. If only a quarter of the later contribution reached that lineage, it rises to **25.6%**. Keeping the full contribution but detecting a quarter of segments gives almost the same zero probability.

This is why I would avoid interpreting the longest plotted segment as a verdict on sustained contact. Even the total count above 0.2 cM is poorly matched by full exposure and perfect detection. The D17 age mixture predicts about 27 under steady contact against 2–8 calls across settings. Neither exposure nor detection has been calibrated. With no exposure to the later contribution, every duration gives identical predictions for this lineage.

## Calculation and checks

We use a 5% contribution at 200 thousand years as a shared background, following the [earlier model comparison](NEANDRETURN.md). The toy genome has 44 equal chromosomes totalling 60 Morgans and 25 years per generation. For a fraction f contributed g generations before sampling, the expected count of segments at least x Morgans long is

```
f × [44 + (60 − 44x)g] × exp(−gx)
```

The first term allows a tract at each chromosome start. The second counts starts far enough from the end. We use a rare-ancestry approximation with Poisson breakpoints, add contributions linearly, and assume independent Poisson bin counts given age. We integrate the steady contribution only over elapsed contact. The age sensitivity uses normal distributions centred on Table 1 with standard deviation 5,000 years, truncated at six standard deviations. This is an assumption about the published errors. For count probabilities p and q, optimal accuracy is one half plus one quarter of their summed absolute difference. Age mixing occurs before this comparison.

No sequence reads were reanalysed. The model omits population drift, pedigree variation, selection, calling errors and dependencies between tracts. Close to a burst, the distribution across real families could be far more uneven.

Run `sh replay_neandwindow.sh` here with curl, uv and Lean via elan. The [analysis](neandwindow.py) checks file hashes and extracts Table 1 and Tables S32–S33. [Report](neandwindow.txt) · [tests](test_neandwindow.py) · [Lean checks](NeandWindow.lean). Tests check numerical integration, age resolution, the no-exposure case and the information gained by separating counts. Lean verifies the length bound and the possible age orderings under the printed intervals.
