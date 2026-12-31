# Could the same ancestry persist as coastal communities changed?

> **Working reconstruction · open for review.** AI-assisted analysis of published summary tables and plotted intervals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20genome%20comparisons). No new sequencing or individual ancestry assignments.

Imagine three generations of children learning to fish at the same river mouth. In one history they all grow up there. In another, relatives from upstream keep taking over the work, marrying locally and teaching their children where to land. In a third, the river mouth changes hands through conflict between close neighbours. All three histories could leave a long sequence of burials with similar regional ancestry.

[Which highland exchanges can the sampled dates reach?](../ecology/HIGHLANDS.md)

[Oakhurst continuity, shared ancestry and dependence between tests](OAKFLOW.md)

The best-supported reconstruction here has **persistent southern ancestry alongside geographically uneven connections**. A population could keep that ancestry while its members moved between shore, estuary and interior. A wide, long-standing distribution could also produce shared ancestry without a recent journey. We can recover more about who shared ancestors than about where they met.

The [southern African study](https://www.nature.com/articles/s41586-025-09811-4) reports distinct ancestry in older genomes and detects incoming ancestry around 1,400 years ago. Its wider analysis includes lower coverage genomes and previously published comparisons. The shore comparison below is our question. The authors did not claim to estimate a coastal effect.

## How many independent comparisons do we have?

I grouped Matjes River, Great Brak River Cave, Cape St Francis and Hartenbos as the southern shore using Fig. 1 and [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx). The rest of the 28 are a comparison set, with no assumption that they shared one inland way of life. The six new genomes used for diploid analysis include just one inland site, Springbokvlakte. Site location records where remains were found. People could have lived, travelled or obtained food elsewhere.

|New genomes|Shore|Rest|Maximum pairs with overlapping date ranges, without reuse|
|---|---:|---:|---:|
|All|11|17|1|
|Excluding Tobias Cave|11|14|1|
|At least 1× coverage|6|3|0|
|Used in diploid analysis|5|1|0|

All ten dates lying entirely beyond 2,000 years BP are coastal. Only Hartenbos supplies a potential overlap at the reported dates. An interval overlap allows contemporaneity without establishing it. The diploid comparison needs at least **575 years** of relative movement in the endpoints, from 2,100 to 1,525 BP. Moving all coastal dates 400 years younger still yields zero diploid overlaps. At 600 years there is one. These are sensitivity scenarios. [Supplement section on dating](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf) explains why individual marine reservoir corrections were omitted. Using the published intervals as hard bounds is conditional. They omit probability outside the ranges. I used the workbook throughout. The youngest Matjes River endpoint there is 2,882 BP, while the article describes a span ending around 2,330. Neither version supplies a contemporary inland diploid comparison.

## What happens if we treat all pairs as evidence for a geographic boundary?

Supplementary Data 15 gives two–two–outgroup divergence estimates. The method uses two copies of the genome from each of two people plus a more distant reference to estimate how long ago populations separated. The basic model assumes a split without subsequent gene flow. The [methods, section 2.17](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf#page=26) discuss robustness to modest gene flow. Sustained movement between shore and interior could itself complicate the interpretation. I took the mean for inland–shore pairs minus the mean for shore–shore pairs. Positive values mean an older estimated separation across locations. These are model years, distinct from burial dates or the time of any migration.

|Units|Difference in years|Possible choices for the single inland label giving at least this difference|
|---|---:|---:|
|Six new genomes|+35,008|1 of 6|
|Adding published Ballito Bay A|+25,551|2 of 7|
|Five equally weighted sites|+10,066|2 of 5|
|Sites excluding Matjes River|−5,053|2 of 4|

Each site pair gets its mean across all cross-site genome pairs. Within-site pairs disappear. Matjes River contributes three of seven genomes. Dropping each other shore site in turn leaves the site difference positive. Dropping Springbokvlakte removes the comparison entirely. Label ranks describe leverage only. Ages and locations are entangled, and every inland pair reuses one genome.

Across all 325 workbook pairs the divergence and sd columns each reproduce the arithmetic mean of their two corresponding component columns to five decimal places. For the 21 pairs among these seven genomes the reported sd ranges from 48,333 to 83,935 years. The median absolute difference between J1 and J2 is 52,435 years. Neither quantity estimates the error on our difference. That would require joint uncertainty across pairs sharing samples and blocks. Averaging standard errors alone does not recover covariance.

## Is one person driving the change?

**All three choices of a single Matjes River genome give a positive contrast**, ranging from +5,884 to +13,109 model years when each site counts once. Their mean recovers +10,066. Removing the settlement changes the sign. Giving it three votes exaggerates the contrast. Those are different sampling problems.

There is also a difficulty that more pairs with the same inland site cannot solve. Suppose every comparison crossing the inland boundary adds the same amount to the distance. The identical numbers would result if that amount belonged to the history of Springbokvlakte alone. There is no pair of distinct inland sites to distinguish those explanations.

I tried a second comparison. For each of the other 19 genomes in Table 15, subtract the inland site's distance to that reference from the original site contrast, then add the average shore site's distance to the same reference. This cancels an additive contribution specific to any one endpoint. It also brings in whatever real relationships those sites have with the reference. The result is a different question about relative affinity. It cannot recover an unbiased boundary effect.

| Sites included | Positive contrasts out of 19 | Median, model years | Range |
|---|---:|---:|---:|
| All five | 15 | +10,237 | −13,929 to +33,398 |
| Excluding Matjes River | 8 | −2,527 | −24,447 to +14,073 |

The same southern genomes enter every row of the calculation. These 19 comparisons are neither independent votes nor equally plausible ancestral sources. The change in the median gives a reason to take the Matjes River signal seriously as a local observation. It offers little basis for extending a single geographic division across southern Africa.

## Which connections are visible?

I read all 66 plotted points and 95% intervals from [Supplementary Fig. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf#page=32). Each panel uses f4(Denisova, southern genome, Mota, comparison). The script checks axis ticks, row labels and point centring. Below are descriptive means in thousandths and counts of intervals excluding zero among three genomes per set.

|Comparison|Matjes River|Recent comparison set|
|---|---:|---:|
|Shum Laka|+0.25, 0/3|−0.97, 1/3|
|Ancient Malawi|+5.89, 3/3|+4.41, 0/3|
|Hadza|+7.85, 3/3|+8.48, 2/3|

The Malawi contrast is positive on average in both sets. Counting intervals alone could suggest a disappearance. All three older genomes come from one site, tests share references and these are nominal intervals. Elsewhere in the figure endpoints for Mandenka, Biaka and Amhara fall within 0.00005 of zero. Avoid strong readings of borderline graphical counts.

The authors use the recent set to demonstrate proxy sensitivity. With Mota against Shum Laka only one comparison detects a signal despite evidence for eastern ancestry using a closer proxy. The supplement explicitly limits deep exclusions to represented sources. A single near-zero contrast constrains a strongly differentiated one-sided input when alternative contributions are bounded. Opposing contributions can cancel in that projection. [Lean](South.lean) checks this algebra and the date bound. Cancellation across every contrast would require additional conditions.

[Ancient eastern and south-central African foragers](https://www.nature.com/articles/s41586-022-04430-9) independently supply a broader geographic context for shared ancestry, though some reference data are shared. The joint picture allows a formerly broad range followed by fragmentation, intermittent inland corridors, and coastal networks with occasional inland links. Strong, sustained inflow from well represented differentiated sources is harder to reconcile with the older southern series. A shared coastal technology could spread through visits with little reproduction. Conversely, migration along freshwater corridors could spread ancestry without seafaring.

The most informative missing comparison is a series from inland river valleys contemporary with the older Cape burials, paired with local mobility and diet evidence at both ends. Persistent differences through time would raise the plausibility of structured residence. Synchronous changes along a river and at its mouth would favour connectivity. Expulsion from prime habitat, voluntary seasonal aggregation and changing predator exposure each need independent evidence about access and local conditions. No face shape or political institution follows from the genetic contrast.

## Reproduce

Run `sh research/fields/diversity/replay_south.sh` from the repository root with curl, uv and Lean 4.36.0 via elan. The [runner](replay_south.sh) pins Python packages. [Code and source hashes](south.py) · [aggregate results](south.txt) · [tests](test_south.py) · [Lean](South.lean). Tests check date matching by enumeration and compare the reference calculation with an independent expansion over ordered pairs of shore sites. Lean verifies the date bound, additive identities and conditional limits for one projection. It does not verify the demographic history or the independence of the samples.
