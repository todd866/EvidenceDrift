# Does a projecting brow shift the load elsewhere?

> **Working simulation · open for review.** AI-assisted follow-up on one prepared skull. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20strain%20tradeoff). Paired measurements of tensile and compressive strain under the same contact would be particularly useful.

**Behind the brow, 20 of the 32 sites stretched less but compressed more after projection.** The same trade-off appears across the skull when we look at the 1,000 largest peaks. The average over all 191,554 elements gives a different answer. Both stretching and compression increased.

I returned to the [connected Halle model](BROWWIDE.md) because its 6.1% reduction in rear tensile strain could conceal costs elsewhere. For each small volume of bone I recorded the greatest stretching and greatest shortening at its centre through time 200. I counted shortening as a positive magnitude. Peaks can occur at different times and along different axes.

## What happens away from the contact?

I ranked the peaks separately in each shape. For example, 876 of the 1,000 highest tensile peaks came from the same elements in both shapes. The remaining 124 places changed hands.

| Peak statistic in the main comparison | Stretching | Compression |
|---|---:|---:|
| Rear patch, 95th percentile | −6.11% | +14.94% |
| Front patch, 95th percentile | −1.63% | +4.55% |
| Highest single value anywhere | −3.41% | −0.01% |
| Mean of highest 1,000 anywhere | −4.43% | +2.75% |
| Mean of highest 1,000 after removing 539 near contact | −4.82% | +2.31% |
| Mean across the whole mesh | +2.90% | +3.73% |

![Changes in average peak stretching and compression by number of elements included, with four settings shown.](fieldplot.svg)

The largest single compression was about 0.116 in both shapes. That is large for a small-strain approximation. Highly local values could reflect concentrated contact on the stepped mesh. I therefore excluded all 52 elements sharing a node with any of the 45 potential contact points, then excluded up to three more layers of neighbours. Each step crosses a shared node, including a corner. These exclusions change the analysis only. The elements still carried load.

I compared the intact field and those four exclusions under four settings. In **all 20 comparisons**, the average of the highest 1,000 tensile peaks fell by 4.1–4.9%, and the corresponding compressive average rose by 2.2–3.0%. The directions hold for every choice of group size from 46 to 2,661. I found that interval by scanning the results. Near its ends some changes are tiny. For sizes 500 through 1,500 the decrease exceeds 3.66% and the increase exceeds 1.21% throughout. These are related calculations on the same scan.

## Did the same sites improve?

At the rear, 28 sites stretched less and 24 compressed more. Twenty did both. When I sorted the two sets of 32 tensile peaks, **every rank fell**, even though four particular sites stretched more. Sorting answers a question about the distribution and loses the locations.

Across the skull, take 0.01 as an illustrative cutoff. There were 383 sites above it in tension before projection and 339 after. Seventy-eight dropped out and 34 newly exceeded it. For compression, the count rose from 551 to 579. Thirty-one dropped out and 59 newly exceeded it. The net changes hide much of the movement.

For the rear sites we can say something about all cutoffs. Add up the amount by which each peak exceeds a chosen cutoff, counting zero below it. In all four settings this total can only fall or stay equal for stretching, and rise or stay equal for compression. The key is that every sum of the largest k compressive peaks rose even though several individual ranks fell. The excess total equals the largest of those sums minus k times the cutoff, allowing k = 0. Counts alone need not obey that ordering.

## What would make the trade-off worthwhile?

Consider a hypothetical cost equal to the sum of rear stretching peaks plus a weight times the sum of rear compression peaks. The first sum fell by 0.01730 in the main comparison. The second rose by 0.01980. A weight below about 0.8735 favours projection, while a larger one favours the original shape. Across settings the crossover ranges from 0.811 to 0.875. No measured injury process supplies that weight.

[Vander Vorst and colleagues](https://pubmed.ncbi.nlm.nih.gov/12941236/) linked skull fracture to modelled tensile strain in the outer compact layer using physical tests and simulation. The present model treats bone as uniform and does not resolve that layer. Our rear sites are defined by geometry, and the 0.01 cutoff is descriptive. Compression could be tolerated differently from tension. A real failure could also change the entire load path. These calculations cannot determine damage, lost function or the advantage of a particular face in a fight.

For the [protective buttressing hypothesis](https://doi.org/10.1111/brv.12112), the important question is where irreversible damage starts. If protecting a small vulnerable region matters most, an increase in many low peaks elsewhere could be cheap. A history of repeated loading with a cost of repair could weight those same changes differently. This experiment supplies one contact and no history of exposure.

## Reproduce

Run `sh replay_browfield.sh` here on Linux with curl, uv, g++ and OpenMP, and Lean 4.36.0 via elan. The [runner](replay_browfield.sh) accepts the absolute path to the segmented NRRD. Thomas Kirchner's [Halle micro-CT](https://zenodo.org/records/6108435) is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [earlier methods](BROWWIDE.md) document the preparation cut, absent jaw, maximum 3 mm volume-preserving shift, free motion and artificial flat contact. The four settings use a 16 mm vertical taper at time steps 0.1 and 0.2, and 8 or 24 mm at step 0.1. The archived runs label taper in 2 mm layers. Reusing the original shape gives six simulations.

The [field recorder](browfield.py) uses a [compiled calculation](fieldpeak.cpp) checked against NumPy on 400 synthetic elements. [Tests](test_browfield.py) also check agreement with the earlier patch results and the rank comparisons. [Lean](BrowField.lean) proves the conditional excess result for integer lists and cutoffs. Python checks the prefix premises on the rear peaks rounded to units of 0.00000001 allowing one last unit per peak, and checks unrounded excess at all observed breakpoints. The auxiliary integral in the region report uses trapezoidal integration of elastic energy density at element centres. It omits within-element variation and measures neither absorbed energy nor damage.

[Simulation checks](browfield.txt) · [Regional results and cutoff counts](fieldcompare.txt) · [Rear ranks](fieldrear.txt) · [Rank sums](fieldtail.txt) · [Contact exclusions](fieldcontact.txt) · [Common ranges](fieldrange.txt)
