# Did the same amount of bone stretch at the same time?

> **Working simulation · open for review.** AI-assisted follow-up on two CT-derived brow strips. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20strain%20timing). Measurements linking the timing and location of strain to observed damage would help most.

[A spatial follow-up](BROWPATCH.md) checks whether sites above the cutoff at the same instant form one connected group.

**A more projecting brow can reduce the number of places that ever experience high strain while increasing the number experiencing it together.** In one straight impact, ten of 25 rear elements crossed a strain of 0.012 in the original shape. At most four did so at once. After projection, seven crossed and five did so at once. Each element represents the same volume. We sample its centre.

The [previous comparison](BROWSECOND.md) took each element’s peak, discarding when it happened. Here I kept the timing through 4,001 samples per fine run. The two counts answer different questions about the extent of the loading. Neither tells us whether the bone cracked.

## Where the difference survives

These are the same 25 rear elements on three reconstructions of the Halle skull. The fraction indicates how much segmented bone a brick needed to contain to enter the model. The entries compare original → projecting for straight contact without smoothing, using strict exceedance of 0.012.

| Bone fraction | Ever above | Most above together |
|---|---:|---:|
| Three eighths | 7 → 10 | 6 → 9 |
| One half | 11 → 13 | 8 → 12 |
| Five eighths | 10 → 7 | 4 → 5 |

On the strictest reconstruction, the split holds for **every cutoff from 0.0117 through 0.0120** across all three smoothing widths and both time steps. At least nine elements cross at some point before projection and at most seven after. The simultaneous count goes from at most four to at least five. At 0.014 with no smoothing, both counts rise instead. On the first skull, using all 32 rear elements, both counts fall at 0.012, from 18 to 12 and 15 to nine.

I chose these cutoffs to explore the simulated range, then selected the interval after seeing the results. At one-half occupancy the ninth simultaneous reading in the original is 0.0119997468. A tiny change in cutoff moves that count. The interval check addresses this concern for the five-eighths example only.

## Check every cutoff

At each sampled time, sort the strains from largest to smallest. Keep each rank's highest value over time. The fifth entry now tells us the highest level that five elements reached together. To count places ever above a cutoff, reverse the operations. Take each element’s highest strain first, then sort. The first entries always agree.

For each matched pair of shapes, compare the ranked lists. If one rank rises and another falls, there are cutoffs that favour each shape. Requiring a difference greater than 0.0002 in both directions leaves room for a cutoff with 0.0001 clearance on either side of the decisive rank. This is an illustrative margin. It exceeds the largest rank change observed on halving the time step in the strict reconstruction, 0.000030 rounded up. It cannot cover all sources of numerical or anatomical error.

| Using all 32 elements, nine angle and smoothing combinations each | Both directions possible, ever | Together | Ever with margin | Together with margin |
|---|---:|---:|---:|---:|
| UNC | 5 | 6 | 3 | 6 |
| Halle, three eighths | 4 | 0 | 2 | 0 |
| Halle, one half | 8 | 6 | 1 | 3 |
| Halle, five eighths | 9 | 9 | 9 | 9 |

The table concerns the choice of cutoff within each measure. The opening example concerns the choice of measure at a fixed cutoff. No frequencies of real blows are assumed. Simultaneous elements may be far apart, and peaks between sampled times could be missed.

## What would make this evidence about injury?

[Postmortem lateral impact work](https://pubmed.ncbi.nlm.nih.gov/15319125/) related modelled compact bone tensile strain to observed fractures. [A separate head model](https://pubmed.ncbi.nlm.nih.gov/24055886/) used a damage law and checked fracture patterns and forces against experiments. Our free strips have neither those boundary conditions nor a calibrated damage law. A history of ritual contests or other violence would require evidence about contact and survival alongside the mechanics. The counts here show why a lower single peak alone cannot settle a claim of protection.

## Reproduce

Run `sh replay_browextent.sh` here on Linux with curl, uv and Lean 4.36.0. An optional first argument accepts the segmented Halle NRRD. The [runner](replay_browextent.sh) uses [Thomas Kirchner's Halle micro-CT](https://zenodo.org/records/6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [UNC scan at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. The [90 simulations](browextent.py) use the [previous solver](browproject.py) with a tensile strain recorder. The output contains aggregate ranks only.

[Ranked values](browextent.txt) · [count code](browcounts.py) · [counts](browcounts.txt) · [tests](test_browextent.py) · [Lean](BrowExtent.lean). Tests compare ranks with direct counts on synthetic traces and recover earlier CT peak summaries. Lean checks the cutoff interval given the four tested rank bounds, in units of 0.00001.
