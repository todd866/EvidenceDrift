# How can Hormuz lead when both ancient and modern groups favour the uplands?

> **Working reanalysis · open for review.** AI-assisted analysis of published group summaries. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Hub%20weighting). Uncertainty estimates and covariances for the ancestry scores would help choose weights.

[Could two Gulf gateways mimic a single source?](HUBNETWORK.md)

**The same 81 groups point to different places depending on how much influence each gets.** Give every group equal weight and a southern Iranian upland point fits slightly better than a point near Hormuz. Weight by reported sample count and Hormuz edges ahead. Yet under that same count weighting, separating ancient and modern groups gives the upland point a lead in both comparisons.

That matters for a history in which people moved repeatedly between the Gulf and the interior. Even if the place with the strongest pooled gradient were on the coast, neither period would have to show its strongest signal there. The pooled result gives little reason to infer a maritime population centre.

## What went into the comparison?

We used [Vallini et al.](https://www.nature.com/articles/s41467-024-46161-7) and their [Supplementary Data 2 and 11](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx). As in [our earlier reconstruction](OOAHUB.md), we correlate modelled travel distance with KB, a corrected measure of allele sharing with Kostenki14. A larger positive correlation fits the proposed gradient better. We compare fixed points at 28.75° N, 52.75° E and 26.25° N, 56.25° E. These are illustrative locations selected during earlier analysis of the same data.

The strict panel retains groups with estimated West Eurasian component above 75%. The counts sum to 288 across 54 ancient groups and 276 across 27 modern groups. Eleven groups have one sample each. Count weighting repeats each **group score** according to its reported count. It cannot recover individual variation. Giving groups equal weight makes small groups influential per sample. Count weighting gives larger collections more influence even if they contain relatives or share a source of measurement error. Neither choice estimates ancient population size.

| Panel | Weight | Upland correlation | Hormuz correlation | Upland wins after omitting one group |
|---|---|---:|---:|---:|
| All | Equal | .341112 | .338581 | 80 of 81 |
| All | Square root of count | .255716 | .255451 | 68 of 81 |
| All | Count | .189421 | .192407 | 2 of 81 |
| Ancient | Count | .773713 | .765347 | 54 of 54 |
| Modern | Count | .619981 | .611247 | 27 of 27 |

The omissions are overlapping sensitivity checks. They give no independent votes or confidence level.

![Both separate panels favour the uplands throughout. The pooled curve crosses zero. A second panel shows the reversal at fixed modern weight.](hubweight.png)

Left, the expanded panel also includes three modern groups from the [southern coverage check](HUBSOUTH.md), with the same caveat about recent admixture. Right, each horizontal slice fixes the total weight assigned to modern groups. The dots show equal and count weighting in the original panel. We evaluated 101 exponents and 81 modern shares. The boundary interpolates between grid points.

## Where the reversal comes from

Modern groups receive one third of the weight under equal weighting and 48.94% by count. Hold that share at one third and change only the relative weights **within** each period. The upland lead of .002531 becomes a Hormuz lead of .004346. Change only the modern share to 48.94% and keep groups equal within periods. The upland lead grows to .003025.

Why does pooling produce a different answer? A correlation rescales distance by its spread. The spread for each candidate changes when the two periods are combined. Averaging the two separate correlations misses this effect.

For an exact accounting, standardise each distance and KB using the pooled weights. Subtract the Hormuz standardised distance from the upland one. Its covariance with standardised KB equals the difference between correlations. Under count weighting this splits into three contributions.

| Source | Contribution to upland minus Hormuz |
|---|---:|
| Within ancient groups on the pooled scale | −.0058682 |
| Within modern groups on the pooled scale | +.0021169 |
| Between period means | +.0007646 |
| Total | −.0029867 |

The between-period term actually favours the uplands. The ancient contribution changes sign when the distances use the pooled scale. Even subtracting each period’s means before recomputing a single correlation gives .470135 upland and .478830 Hormuz. This adjustment still imposes one scale across both periods.

## How far does the conclusion travel?

Searching all 4,781 candidate cells moves the combined peak from 28.75° N, 52.75° E to 27.25° N, 56.75° E under count weighting. Omitting the Iron Gates Mesolithic group under that weighting moves the peak another 1,154 km to 17.25° N, 53.75° E. The fixed comparison and the map maximum answer different questions.

The oldest group mean in this panel is 35,208 years ago. A network linking the uplands and the Gulf during the proposed 70,000–45,000-year interval remains plausible. These later groups cannot establish which way people, tools or knowledge moved then. The reversal also leaves the evidence for deeper African ancestry intact.

## Reproduce

Run `sh replay_hubweight.sh` here with curl, uv and Lean via elan. The [reader](oahub.py) verifies the workbook and terrain hashes. The [analysis](hubweight.py) uses the same half-degree grid, −80 m sea level and fivefold water cost throughout. Candidate cells stay within 2,000 km of at least one original group even in omission runs.

[Report](hubweight.txt) lists changes of maximum by exponent, then omission diagnostics for each panel. The three fixed scores following the maximum are upland, Hormuz and a Levant comparison. [Tests](test_hubweight.py) check replication, omissions, centring and decomposition. [Lean](HubWeight.lean) checks that the count-weighted sign survives a hypothetical perturbation of up to .0009 per contribution. This is an arithmetic bound with no empirical error model.
