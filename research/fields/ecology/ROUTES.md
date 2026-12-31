# How far did inland connections reach?

[Follow-up using the earlier paper’s 41 variables](CENTROIDS.md) recovers 17 of the 18 broad matches. The all-variable fit below remains a sensitivity check.

> **Working reconstruction · open for review.** AI-assisted reanalysis of geological samples and published source distances. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Kalahari%20silcrete). The independent fit below did **not** reproduce the published distances.

Picture a worker in the Tsodilo Hills finishing a stone point. The discarded flake may have come from rock collected more than 200 km away. A family could have picked it up on a seasonal circuit. A succession of hosts could have exchanged partly worked stone. The first history gives one family knowledge of a large territory. The second lets people stay close to home while their relationships carry things far beyond it.

**I would include long inland connections in the comparison with coastal life.** The strongest evidence here is for movement of material. I would leave the size of any person's travel range open. The case for a specific nearby river connection is weaker than I expected.

## What survives a change of source?

[The multi-site study](https://doi.org/10.1016/j.jhevol.2016.05.004) compares stone waste from Botswana with four geological regions. For Tsodilo the sampled Lake Ngami sources lie about 220 km away and the Boteti examples about 250–295 km away in a straight line. The authors also considered nearer sources. These distances depend on the rock actually originating in the sampled areas. A chemically similar outcrop nearer the shelter could change the history.

I read the two closest reported regions for every flake in supplementary Tables S3–S5. The study treats a squared distance of at most 11.34 from a region's chemical centre as a match. The last column tries a tighter radius, 7.815 in squared units, the approximate 95th percentile for three degrees of freedom. Neither threshold gives the probability that a source is correct.

| Site | Tested | Closest passes 11.34 | Second also passes | Closest passes 7.815 |
|---|---:|---:|---:|---:|
| Corner Cave | 26 | 13 | 8 | 10 |
| Rhino Cave | 18 | 3 | 0 | 0 |
| ≠Gi | 24 | 2 | 1 | 1 |

All 18 passing first choices are Boteti or Ngami. All nine passing alternatives switch between those regions. At Corner Cave alone, six first choices are Boteti and seven Ngami. Allow either qualifying candidate for each flake and Boteti can have **one to nine** of the thirteen. Both regions still appear. This result is conditional on the two reported candidates and the fitted distances. It does not exclude other sources. At Rhino Cave the case is particularly sensitive to the cutoff.

### One nearby route needs clarification

[The accepted manuscript, Table 2 and pp. 16–17](https://cris.brighton.ac.uk/ws/files/408381/JHE%20Mobility%20R2%2016-5%20Postprint%20Version%20(1).pdf) gives 14 matches at Corner Cave including CC-24, possibly from the Okavango near Shakawe about 60 km away. [Supplementary Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S0047248416300252-mmc2.docx) puts Okavango first for that flake with a squared distance of **98.691**. Its runner-up is 217.527. Even the closest lies beyond 11.34. The reported relative probability rounds to 1.000 because the alternatives fit even worse. I would leave this flake unassigned pending clarification of the table or analysis version. This says little about whether anyone visited the river.

## Can we recognise a known source at a new location?

I used the [2013 reference spreadsheet](https://ars.els-cdn.com/content/image/1-s2.0-S0047248413000274-mmc1.xls) and [2016 flake spreadsheet](https://ars.els-cdn.com/content/image/1-s2.0-S0047248416300252-mmc1.xlsx). The reference has 86 rocks, 60 chemical measurements and four regions. I grouped identifiers by removing their final slash and specimen number, giving 25 location codes. For each code I withheld all its rocks, fitted the model on the rest and asked which region was closest. Each rock was tested once. The test assumes those codes mark meaningful sampling groups.

| Independent fit | Closest region correct out of 86 | Correct and accepted | Wrong and accepted | Rejected |
|---|---:|---:|---:|---:|
| No ridge penalty | 56 | 12 | 0 | 74 |
| Penalty 0.1 | 58 | 37 | 15 | 34 |
| Penalty 1 | 58 | 47 | 22 | 17 |

Always guessing the largest region, Ngami, would get 47 right. Keeping the same cutoff while changing how correlated chemical measurements are weighted changes the willingness to assign a source dramatically. Errors within one location can travel together. These counts do not estimate the published model's error rate.

My unpenalised fit to all the reference rocks reproduced **zero of 68** reported nearest squared distances within 0.001 and accepted no archaeological flakes. That failure limits my confidence in independent verification. It cannot tell us whether the discrepancy comes from preprocessing, variable exclusions, software settings or another cause. The original fitted coefficients, input handling and analysis syntax would help. The earlier table calculation uses the published scores directly and remains separate.

The refit sets below-limit values to zero, caps greater-than entries at the stated bound and substitutes zero for NSS in three Corner Cave rows including CC-24. The latter two choices are mine. Output also gives half-limit substitutions for censored low values. Each training set supplies within-region scales and pooled covariance. I remove zero-scale columns and eigenvalues at or below 10⁻¹⁰, add the specified penalty to retained eigenvalues, then measure distance in the three directions separating the transformed centres using the empirical pooled covariance there. A fixed cutoff across fits is a sensitivity exercise. It has no guaranteed coverage on new rocks.

## What this does to the coastal history

The study deliberately sampled varied, suitable waste flakes. Their proportions cannot tell us how much stone moved each year. Corner Cave lacks a secure date in this study. The [earlier White Paintings Shelter work](https://pubmed.ncbi.nlm.nih.gov/23453438/) adds another setting for distant procurement but the studies share geological references. I would avoid joining these finds into a single contemporaneous network around 100,000 years ago.

A maritime crossing can open a route that walking cannot. An inland journey can connect people who see one another only when water and game permit. For [coastal stone](COBBLES.md) and [island obsidian](OBSIDIAN.md) I would ask the same question as here. Did the people who learned to make the tools also travel the route, or could they rely on others to bring material? That distinction changes who can offer refuge, exclude a newcomer or pass on knowledge of a dangerous journey. Chemical distances alone cannot answer it.

## Reproduce

Run `sh replay_routes.sh` here with curl, sha256sum, uv and Lean 4.36.0 via elan. The [script](replay_routes.sh) downloads and checks three publisher supplements in a temporary directory. No spreadsheets are redistributed. [Code](routes.py), [output](routes.txt) and [tests](test_routes.py) include the site holdouts and a separate full-dimensional check of the distance calculation. Output columns after a flake site in each refit are Boteti, Ngami, Okavango, Xaudum and rejected, followed by agreement with the thresholded supplement including shared rejections. [Lean](Routes.lean) checks the CC-24 inequalities and the Corner Cave switching bounds given the counts. It does not validate any geological assignment.
