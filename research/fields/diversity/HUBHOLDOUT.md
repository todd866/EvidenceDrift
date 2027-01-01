# Does the Southwest Asian genetic gradient reach the earliest groups?

> **Working reanalysis · open for review.** AI-assisted comparison using published group summaries. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Hub%20transfer). Ancient groups on both sides of the proposed hub would greatly improve the comparison.

[Which ancestry adjustment changes the oldest slope?](HUBADJUST.md)

**The map predicts differences within three younger periods. It gets the direction wrong in the oldest six groups.** This limits how far we can project a later pattern back through time. All six come from Europe, with mean dates from 29,800 to 35,208 years ago. Even the earliest falls roughly ten millennia short of the proposed hub interval of 70,000–45,000 years ago.

One plausible history combines a Southwest Asian staging population with later regional differentiation in Europe. An alternative is that later movements around Southwest Asia created much of the observed gradient. The oldest European scores cannot tell us which history supplied most migrants, where knowledge accumulated, or how often coastal groups exchanged people with the interior.

![Distances from the uplands have a negative slope in the oldest group. Sunghir stands out close to Kostenki.](hubholdout.png)

Lines show unrestricted fits within each period. The prediction exercise below instead learns a slope from the other periods.

## How well does a map travel across time?

[Vallini et al.](https://www.nature.com/articles/s41467-024-46161-7) estimate KB, a corrected score for sharing derived alleles with the ancient genome Kostenki14. In their expansion model, more distant groups should tend to have higher KB. We also try a simpler explanation. Perhaps groups near the reference burial in Russia share more alleles with it. For this comparison we reverse distance to make proximity positive in direction.

We used the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx), Supplementary Data 2, 3, 10 and 11. We retained the 54 dated groups with estimated West Eurasian Core above 75%. We subtracted each period's average from both score and predictors. We fitted nonnegative slopes on three periods, then predicted deviations in the fourth. This tests relative differences given the period mean. It cannot predict the mean itself. All fitted predictors use the same groups.

| Mean ages in millennia | Groups | No gradient | Uplands | Hormuz | Levant | Kostenki proximity |
|---|---:|---:|---:|---:|---:|---:|
| Through 5 | 26 | 25.17 | 22.67 | 24.82 | 26.80 | 31.68 |
| Over 5 through 10 | 17 | 45.39 | 27.79 | 28.91 | 45.90 | 44.79 |
| Over 10 through 20 | 5 | 66.36 | 37.38 | 39.51 | 60.56 | 72.17 |
| Over 20 | 6 | 62.20 | 81.26 | 80.44 | 61.99 | 62.20 |
| All held-out groups | 54 | 42.32 | 36.79 | 37.72 | 42.14 | 45.02 |

Errors are root mean squared deviations in units of 0.0001 KB. Smaller is better. The uplands give the lowest pooled error across all four age partitions and both travel models checked. In the main partition the upland and Hormuz predictors correlate .973 after centring, so little separates their predictions. Adding Kostenki proximity to the uplands increases pooled error to 42.03.

## What breaks in the oldest band?

Across all 54 groups upland distance correlates .810 with KB. Within the six oldest it correlates **−.427**. The upland correlation stays negative in all six single omissions, from −.592 to −.387. The Hormuz correlation also stays negative. Combining these six with the five from 10–20 millennia gives the positive result in [the earlier timing analysis](HUBTIME.md). No group bridges the interval from 15,411 to 29,800 years.

Kostenki proximity correlates .816 with KB among the six. Removing Sunghir lowers this to .216. Among all 720 permutations of the six observed scores across fixed locations, 38 give a gap between proximity and upland correlations at least as large as observed. The comparison was exploratory, and shared population history makes exchangeability doubtful. The younger groups give the proximity predictor zero slope under the sign constraint. This explains its failure to improve prediction of the oldest band despite the strong local correlation.

There is also a geometric ambiguity. In the six oldest groups, Kostenki proximity and upland distance correlate −.812. Within periods across all 54 groups they correlate −.034. The European subset gives limited leverage to separate regional relatedness from a reversal in the Southwest Asian gradient.

## How much depends on the correction?

For the six, the upland correlation with *uncorrected* Kostenki sharing is −.008. The correction contributes materially to the negative result. Subtracting raw sharing with Ust’Ishim or Tianyuan from raw Kostenki sharing gives correlations of −.555 and −.483 respectively. These contrasts use different assumptions and cannot estimate the same ancestry component on their own.

Across all periods after centring, the upland slope in units of 0.0001 per thousand route kilometres breaks down as follows. Raw Ust’Ishim sharing contributes +32.324, the raw Kostenki minus Ust’Ishim difference +30.630 and the change from raw Kostenki to KB −24.056. The total is +38.897 before rounding the components. This accounting identity assigns no causal shares. It shows that the correction weakens a broader positive gradient while making the oldest slope more negative.

Four of the six oldest groups also supply the western reference mean in [our reconstruction](HUBPROXY.md). Holding published basal shares fixed, omitting each reference in turn from that calibration keeps the six-group upland correlation between −.428 and −.426. Omitting Krems pushes the lowest estimated component below the 75% cutoff. We deliberately retain all six for that sensitivity comparison. The upstream estimates and selection of illustrative points used overlapping data. Only the regression slopes are held out.

## Reproduce

Run `sh replay_hubholdout.sh` here with curl, uv and Lean via elan. The [reader](oahub.py) verifies both input hashes. We use the [original route assumptions](OOAHUB.md) with a −80 m threshold and water cost five, then direct spherical distances. The nearest grid point to the reference burial is added separately because it lies north of the search area. Locations are proxies for groups and can differ from ancestral homes.

[Code](hubholdout.py) · [all sensitivity results](hubholdout.txt) · [tests](test_hubholdout.py) · [replay](replay_hubholdout.sh). The eight error columns in the report follow the table, then each Southwest Asian predictor paired with Kostenki proximity. [Lean](HubHoldout.lean) checks that a positive transferred slope increases squared error relative to zero when the held-out centred cross product is negative. The historical interpretation remains empirical.
