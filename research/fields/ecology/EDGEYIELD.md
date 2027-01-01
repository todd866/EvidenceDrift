# Did toolmakers get more edge from stone when the shore moved away?

> **Working analysis · open for review.** AI-assisted reanalysis of open excavation records. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Pinnacle%20Point%20edge%20yield). Refits linking flakes to individual cores would help distinguish manufacture from transport and discard.

A traveller carrying a limited weight of stone can take many small cutting pieces or a few large ones. At the same shape and density, eight pieces at half the linear scale weigh as much as one large piece. Together they offer four times its edge length. Whether they can do the same work depends on the task, how they are held and how long each lasts.

**The glacial deposits at Pinnacle Point 5–6 contain more recorded edge per gram in all four stone groups. Much of that difference goes with smaller pieces.** The change in size could itself reflect technical skill, planning and a different division of work between places.

## A changing journey

[Wilkins and colleagues (2017)](https://doi.org/10.1371/journal.pone.0174051) compare deposits from three marine isotope stages. Their approximate mean distances from the cave to the shore are 1.4 km in MIS 5, 15 km in MIS 4 and 8 km in MIS 3. Individual episodes vary. This sequence starts later than the [nearby PP13B comparison](CAVEFLOOR.md). The [stone source evidence](COBBLES.md) suggests greater use of inland silcrete outcrops during MIS 4. A household could collect stone inland, work it near the cave and carry selected pieces to a shore camp. Reversing the direction of transport could leave different debris at the cave even with the same manufacturing skills.

I reproduced all 12 published sample sizes and mean edge-to-mass ratios from 3,579 measured pieces with material and stage recorded. The study treats this ratio as one indicator of flaking efficiency and separately considers blade production, cores and other evidence. It explicitly distinguishes the measure from functional performance.

| Stone | MIS 5 mean edge/mass | MIS 4 | MIS 3 | Median mass in grams, oldest to youngest |
|---|---:|---:|---:|---|
| Quartzite | 19.29 | 29.25 | 18.11 | 7.04 → 4.20 → 7.94 |
| Silcrete | 35.87 | 66.86 | 51.38 | 3.10 → 1.00 → 1.29 |
| Quartz | 21.56 | 42.02 | 32.24 | 6.18 → 1.80 → 2.90 |
| Chert or chalcedony | 50.48 | 69.06 | 58.22 | 3.55 → 1.00 → 1.13 |

Averaging ratios gives every piece equal weight. Dividing total edge by total measured mass gives heavier pieces more influence. The MIS 4 peak survives that change for every material, including when restricted to the flake and blade classes. For silcrete the pooled ratios are 15.99, 25.10 and 21.54. The measured pieces omit much of the assemblage. In MIS 4, for instance, only 1,242 of 5,421 silcrete records contribute. The mass of a starting core and all the products removed from it are unknown here.

## How much changes at a similar mass?

At similar shape, length scales as the cube root of mass M. Edge per gram then scales as M raised to −2/3. To separate the factors exactly, I switched to geometric means. For each stage comparison, the geometric mean edge/mass ratio equals the size factor times the ratio of geometric means of edge divided by the cube root of mass. The first three numerical columns below use this identity. The fourth uses a separate comparison.

| MIS 4 relative to MIS 5 | Geometric edge/mass ratio | Size factor | Remaining factor | Edge ratio within 5% mass |
|---|---:|---:|---:|---:|
| Quartzite | 1.469 | 1.429 | 1.028 | 1.013 |
| Silcrete | 1.984 | 1.865 | 1.064 | 1.040 |
| Quartz | 2.049 | 1.920 | 1.067 | 1.004 |
| Chert or chalcedony | 1.998 | 1.936 | 1.032 | 0.949 |

For each MIS 4 piece I took the mean log edge of all comparison pieces of the same material for which heavier mass divided by lighter mass was at most 1.05. I averaged the differences in log edge over matched MIS 4 pieces and exponentiated. Coverage was 550/556 for quartzite, 1,222/1,242 for silcrete, 53/107 for quartz and 60/139 for chert or chalcedony. Comparison pieces can be reused. These figures describe the available material. They do not represent independent experiments.

**The smaller remainder depends on how we compare pieces.** Estimating the log edge versus log mass slope separately by material after centring within each stage gives 0.267 for silcrete. Using that slope in place of one third gives a remaining factor of 1.000 to three decimals for MIS 4 versus MIS 5. Restricting the 5% comparison to complete flakes and blades gives 1.030 with only 239 matched MIS 4 silcrete pieces. Fragmentation, missing completeness and selection into measurement matter.

For MIS 4 versus MIS 3 the silcrete edge ratio at similar mass is 1.009. Restrict to the 778 MIS 4 pieces with at least one match under the same recording code. It becomes 0.993 with all eligible comparisons and 0.947 when the comparisons must also share the code. Codes can coincide with different deposits. The change cannot identify an observer effect.

## The history I would carry forward

I would give more weight to changes in the size and movement of stone products across the exposed plain. Making smaller pieces, choosing which to carry, breaking them in use and leaving different parts of production at different camps can all shape this record. The comparison offers less support for a large increase in edge at a fixed mass. Conditioning on mass removes one of the ways a technical change could work. A reconstruction of coastal skill should retain that pathway.

## Reproduce

Run `sh replay_edgeyield.sh` here with curl, sha256sum, uv and elan. The [replay](replay_edgeyield.sh) checks both workbook hashes from Wilkins et al., PLOS ONE, CC BY, [S4 Table I](https://doi.org/10.1371/journal.pone.0174051.s004) and [S5 Raw Data](https://doi.org/10.1371/journal.pone.0174051.s005). The [analysis](edgeyield.py) checks each recorded ratio against edge divided by mass. [Full output](edgeyield.txt) includes 1%, 5% and 10% matching windows. [Tests](test_edgeyield.py) check scaling, factorisation and match eligibility. [Lean](EdgeYield.lean) checks the half-scale example and a geometric prediction using the two silcrete median masses. It does not certify why the pieces changed size.
