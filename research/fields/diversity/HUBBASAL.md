# Can one missing ancestral population reconcile two genetic maps?

> **Working reanalysis · open for review.** AI-assisted comparison of published summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Basal%20reference).

[Which periods supply the geographical contrast?](HUBTIME.md)

An unsampled lineage called Basal Eurasian figures in reconstructions of the first movements across Eurasia. How much ancestry it contributed depends on how researchers represent that missing population. **Changing one shared reference can move the estimated shares a long way while preserving a geographical ranking.** It also leaves a striking discrepancy between two studies.

## Two estimates of the same broad history

[Lazaridis and colleagues](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/nature19310_article_0.pdf) used qpAdm to estimate 44 ± 8% Basal Eurasian ancestry in Natufians and 48 ± 6% in Neolithic Iranians. [Vallini and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10963722/) used allele sharing with Ust’-Ishim and a deliberately conservative reference from the Gumuz population. In their table the Natufian estimate is **15.15%** and the Ganj Dareh Neolithic estimate **7.19%**.

Suppose we move the reference until the Natufian estimate equals 44%. Ganj Dareh would reach only **20.9%**. The estimates for Tepe Abdul Hosein and Wezmeh would reach 26.1% and 26.9%. No common multiplier brings both Natufians and Ganj Dareh into the earlier study's respective one-standard-error bands.

These are related samples and different statistical models. Vallini's table lists two Natufian and three Ganj Dareh records, including newer data. The older Iranian estimate is a group comparison. Neither sample equivalence nor independent replication can be assumed. The bands here are numerical targets. This exercise cannot assign a significance level to the discrepancy or identify which estimate is closer to the historical share.

## Why moving the reference has limits

Let U measure sharing with Ust’-Ishim. The hub model uses a common baseline B and a lower reference R. For a group with U below B, its estimated basal share is (B − U) / (B − R). Other groups receive zero. Replacing R changes the common denominator. The ratio between positive shares stays fixed at **2.107** for Natufians versus Ganj Dareh.

Even allowing the baseline to move, fitting both target bands would require B of at least **.50825**. The difference in U between the two groups is .008831. Their predicted shares can differ by at most .10 within the bands, so B − R must reach .08831. Ganj Dareh then requires B at least .471158 + .42 × .08831. The largest U in the sharing table excluding Ust’-Ishim itself is .485425. This comparison gives a sense of scale. It imposes no biological upper bound.

I recovered B = .479136723182 from the published Natufian share and the Gumuz reference. With that one calibration the calculation reproduces the remaining 110 shares and all 111 [corrected western scores and fractions](HUBPROXY.md) within 10⁻¹⁰. The baseline was inferred from the output, so this is a consistency check.

## Does the region change?

![Hormuz leads the Levant reference across the tested changes, with jumps when the group list changes](hubbasal.png)

We compared the same [upland, Hormuz and Levant locations](HUBPOWER.md) under three changes.

- Use each of the 13 workbook reference points with U below .45, including Gumuz. These are geometric sensitivity checks. Several groups have complex recent histories of their own and none is assumed to represent the missing population. Hormuz remains ahead of the Levant reference throughout. The uplands and Hormuz exchange places.
- Move the reference toward the baseline in 21 steps from one to three times the original basal shares, using five possible directions. The Hormuz lead over the Levant in correlation units ranges from .078 to .139 for the original 81 groups and .088 to .134 after reapplying the 75% western component rule. At triple shares only 43 groups remain, 15 with mean dates older than 5,000 years. Moving a reference changes both the estimated ancestry and whose history enters the map.
- Substitute the U values of the four early western reference groups as alternative baselines one at a time. Between 75 and 100 groups qualify. Hormuz still leads the Levant. These substitutions deliberately depart from the paper's calibration.

The synthetic reference travels from the Gumuz coordinates toward a point with U equal to B, Tianyuan sharing equal to the four western references' mean, and Kostenki14 sharing K between .530 and .550. At multiplier m the remaining distance to that point is 1/m of its starting value. This design holds the untruncated eastern fraction of total ancestry constant while shifting the allocation between basal and western components. The five lines explore K uncertainty along that restricted family. The graph connects sampled values. Threshold changes can occur between them.

**The broad geographical comparison is more stable here than the ancestry percentages.** The exercise uses the same later populations and routes throughout. Shared drift in a population expanding from Southwest Asia could leave this pattern even if the people maintaining maritime skills lived elsewhere. The analysis cannot locate the missing lineage, identify a departure point from Africa or establish settlement along a particular coast.

## Reproduce

Run `sh replay_hubbasal.sh` here with uv, curl and Lean via elan. The [reader](oahub.py) verifies the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) and elevation grid. Tables 3, 10 and 11 enter the correction. The route calculation retains the [earlier assumptions](OOAHUB.md). [Analysis](hubbasal.py) · [Results](hubbasal.txt) · [Tests](test_hubbasal.py) · [Lean](HubBasal.lean). Lean checks the necessary baseline bound in integer millionths using conservative rounding. It assumes the target inequalities and makes no empirical claim.
