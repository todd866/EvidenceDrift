# What else changed when the brow projected farther?

> **Working reconstruction · open for review.** AI-assisted analysis of archived measurements and synthetic geometry. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20socket).

Imagine two generations fishing from the same landing. In one, a young man needs a reputation for standing his ground to get a place in a crew. In the next, relatives secure places for good navigators. Public fights could continue in both generations while the cost of losing one changes dramatically. Or the best navigator could also be the person expected to fight. [Who has to prove himself?](CONTESTS.md) and [where families assemble](../ecology/GATHER.md) bear on how these arrangements might persist.

We run into a similar problem when trying to read that history backwards from a face. **A more projecting brow can accompany either more or fewer paths on which bone gets in the way of an approaching object.** In two simulations even the full lists of measurements are identical between alternatives. The difference is which measurements belong to the same face.

## A clue from seven fossils

The [earlier three of seven candidate matches](RIMS.md) in the [Howells archive](https://volweb.utk.edu/~auerbach/HOWL.htm) had an arch projecting 5 mm farther on average and a cheek 3.25 mm shorter below the eye. Look at the opening between them.

| Mean in mm | Earlier three | Later four | Earlier minus later |
|---|---:|---:|---:|
| Socket height OBH | 33.67 | 30.75 | +2.92 |
| Minimum cheek height WMH | 24.00 | 27.25 | −3.25 |
| Arithmetic sum | 57.67 | 58.00 | −0.33 |

A lower margin farther down could account for both changes. But [the guide, pp. 18, 46 and 54](https://boneclones.com/media/PDF/HCIFS-DIGITIZER-SOP_Editable-version_January-2019LO.pdf#page=18) measures socket height perpendicular to the orbital axis and takes the shortest cheek dimension. The two lines need not meet. Their sum checks for cancellation and has no status as a measurement of total face height.

Nine of twelve earlier–later pairs show both a taller opening and a shorter cheek. Only three have sums within 1 mm. Pair differences span −5 to +4 mm. Drop one specimen from each period and the mean difference in sums ranges from −2 to +1.50 mm. Independent rounding of ±0.5 mm per reading alone allows −2.33 to +1.67 mm for the full comparison. Substituting the Skhul V cast changes the observed gap to −0.67 mm. These comparisons reuse specimens. [The 80 ka division](https://doi.org/10.1086/677209), geography, restoration and availability of seven matches out of 22 leave the direction of change in any one lineage open.

### Would ordinary variation give that cancellation?

Within collection and recorded sex, the cheek slope per mm of socket height is −0.018 in 1,368 records marked male and −0.083 in 1,156 marked female. A fixed sum predicts −1. After adjusting both dimensions for skull size (geometric mean of NOL, XCB and BBH), face breadth ZYB, upper face height NPH and socket width OBB, slopes are −0.249 and −0.295. Conditioning on shared dimensions can itself produce an inverse relation. Skull-based sex assignment can also sort faces by shape.

I centred each column within collection and sex before fitting linear regressions with intercepts. For a separate fossil check, I fitted uncentred regressions in the male reference series and compared fossil residuals. Adjusting for size alone gives a +2.73 mm gap in sums. With all four predictors it is −0.58 mm. The small raw difference is a poor basis for fixing one margin in place.

## Hold the eye still and move the rim

Use the [two published CT summaries](https://pubmed.ncbi.nlm.nih.gov/21242432/) transcribed [here](RIMDEPTH.md). Try a 3 mm taller opening. It could expand above the eye, below it or both. The globe could also move during growth. The fossil arch measurement uses the forehead as reference, so it cannot tell us the forward movement relative to the eye. All edits below are illustrative.

A circular probe of radius R moves horizontally towards a circular eye of radius E = 12 mm. At height h the upper point of the rim leads the eye by

    E − d + √(R² − (E + g − h)²) − √((R + E)² − h²)

Here d is depth behind the eye apex and g is the gap above the eye outline. A missed rim counts as no interception. For the lower point reverse h and use its own measurements. Count a strict positive lead at either point across 2,401 heights from −12 to +12 mm in 0.01 mm steps.

| At the two mean geometries, R = 35 mm | First series | Second series |
|---|---:|---:|
| Original | 0 | 0 |
| Upper point 4 mm forward, extra 3 mm below | 203 | 151 |
| Same advance, extra height shared equally | 136 | 101 |
| Same advance, extra 3 mm above | 68 | 45 |

At h = 11 mm in the first series the eye arrives first, then the advanced rim arrives first, then widening above the eye reverses that gain. Moving the upper point forward only 1 or 2 mm gives zero interceptions here.

## Keep the measurements and change who has them

Use the upper point alone. Generate separate sorted depth and gap lists by rescaling squared ranks starting at zero to the published means and sample standard deviations. Move each point 1 mm forward and 3 mm up. Use R = 20 mm. Count paths gained minus paths lost over all synthetic orbits, holding each pairing fixed through the edit.

| Synthetic set | Same ranks | Opposite ranks | Range over all pairings | Total paths |
|---|---:|---:|---:|---:|
| 15 orbits | +29 | −213 | −225 to +72 | 36,015 |
| 12 orbits | +144 | −11 | −58 to +153 | 28,812 |

Same ranks pair the deepest rims with the biggest gaps. Opposite ranks pair them with the smallest. For the bounds an assignment solver pairs each depth with one gap using the net count across all heights as its score. These are small changes. With 2 mm forward instead, every pairing gains paths in both sets. Using linear ranks instead of squared ranks at 1 mm, every pairing loses paths in both sets. Linear ranks allow some points ahead of the apex. These are examples of what the summaries allow. We have no estimate of the actual pairing or distribution. Each output column is optimized separately.

The [fighting hypothesis](https://doi.org/10.1111/brv.12112) has room for a local protective benefit even as the rest of the face changes. Growth that rearranges the socket could also use up that benefit. First contact leaves force, fracture and injury unresolved. Two points omit most of the orbit, soft tissues and posture. Grid counts carry no frequencies of real blows.

For a coastal history around 100,000 years ago, the critical overlap is between people exposed to blows, people whose later opportunities depended on their outcome, and people with anatomy that made a difference in those encounters. Food preparation, migration and changing rules of recruitment could rearrange that overlap while leaving the number of fights unchanged. The same possibilities apply to inland hunting parties. Neither these seven skulls nor the CT summaries establish who lived in either setting.

## Reproduce

Run [replay_aperture.sh](replay_aperture.sh) with sh, curl, uv and Lean via elan. The [analysis](aperture.py) checks archive hashes and the published CT summaries. It compares with [all outputs](aperture.txt). [Tests](test_aperture.py) check distances at eye contact and enumerate all pairings in a small case. [Lean](Aperture.lean) checks rounding bounds and the integer squared comparison for the single example at 11 mm. It makes no claim about ancient behaviour.
