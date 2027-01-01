# What changed at Bacho Kiro between 45,000 and 35,000 years ago?

> **Working source audit · open for review.** AI-assisted reanalysis of published allele-sharing statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bacho%20Kiro%20affinities). A repeat with recent Neanderthal segments masked and the same markers across contrasts would help distinguish histories.

[How does ancestry change between occupations of Bacho Kiro?](NEANDSITES.md)

[How close were the tools used to classify these genomes?](HUBTOOLS.md)

[What happened when the long Oase Neanderthal regions were removed?](BACHOMASK.md)

**Three early people from a Bulgarian cave each share more alleles with Tianyuan in China than with Kostenki in Russia. A later person from the same cave shows the reverse.** The clearest change in direct comparisons is on the Kostenki side. A simple account in which a connection with the east disappeared misses that asymmetry.

[Hajdinjak and colleagues](https://doi.org/10.1038/s41586-021-03335-3) report early remains dating to 45,930–42,580 calibrated years ago and a later individual around 35,000 years ago. The early group reaches the closing part of the [proposed Southwest Asian hub period](OOAHUB.md). These people were already in Europe. The cave tells us about relationships after dispersal and cannot locate their earlier meeting places.

## Two ways to ask about the same four people

We read eight matrices from [Supplementary Information 5, printed pages 54–61](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf#page=54). Each D statistic compares sharing of genetic variants relative to Mbuti. Its Z score divides the estimate by a standard error from a block jackknife. Larger absolute scores indicate stronger evidence against symmetry. They do not measure ancestry percentages.

| Which comparison? | Signed Z scores |
|---|---|
| Tianyuan versus Kostenki14 for each early person | +4.21, +3.35, +3.17 |
| Tianyuan versus Kostenki14 for the later person | −10.79 |
| Earlier versus later with Tianyuan fixed | +0.98, +3.07, +2.65 |
| Earlier versus later with Kostenki14 fixed | −13.16, −11.26, −10.45 |

The first two rows reproduce the direction reported in the paper. The early range exactly matches page 44 of the supplement. In the third row all three signs still favour the earlier sample, but only one reaches three standard errors. In the fourth row every comparison strongly favours the later person. A decline in Tianyuan affinity remains possible. We cannot estimate how much each side contributed by subtracting Z scores.

![Left, each Bacho Kiro genome compared against Tianyuan and another reference. Right, earlier versus later Bacho Kiro genomes for each reference.](bacho.png)

The figure selects eight references. Positive values on the left favour Tianyuan, with the self-comparison left blank. Positive values on the right favour the earlier cave sample. Shading marks ±3. Goyet in Belgium is instructive. The early people show no consistent preference between Goyet and Tianyuan, yet all three favour Goyet over Kostenki (Z from 3.24 to 4.25). The choice of a European reference matters.

## How often does the order reverse?

There are 23 non-cave references in common, hence 253 distinct pairs. For each pair we ask whether **all three early comparisons** reach the specified magnitude in one direction and the later comparison reaches it in the other. We also hold each reference fixed and compare early with late. All 69 direct contrasts agree on reversing the order of the cave samples and changing sign in the reciprocal table.

| Minimum absolute Z | Reference pairs reversing | Reversals excluding LBK | Fixed references favouring all three early | Fixed references favouring late against all three |
|---|---:|---:|---:|---:|
| 1.96 | 39 | 33 | 1 | 17 |
| 3 | 19 | 13 | 1 | 17 |
| 4.079 | 5 | 1 | 1 | 17 |

The last cutoff uses two-sided normal tails with a Bonferroni allowance of .05 across 4 × 253 + 69 contrasts, plus .005 for displayed rounding. It is an exploratory stress test. Removing the LBK reference keeps this cutoff fixed. Four of the five remaining reversals at the strict threshold involve that much later farming reference. Oase versus Kotias is the sole other pair. These comparisons reuse people, genomic regions and populations. Counts cannot be interpreted as independent migrations.

The one reference consistently favouring the earlier group is Oase in Romania (Z 5.52–6.31). The authors point out that recent Neanderthal ancestry could contribute to this affinity. The later person shows stronger sharing with a wide range of references including Siberian Yana and Mal’ta. That breadth makes a simple east–west division especially misleading.

## What kind of history could leave this pattern?

Several related populations could have dispersed from a connected region, with different branches reaching Europe and eastern Asia. Later arrivals or mixing in Europe could raise affinity to Kostenki-related populations while retaining some earlier ancestry. A different possibility is that the two occupations sampled distinct groups using the same landscape intermittently. Four genomes separated into two time windows cannot tell us whether people met locally, how many families moved or where their shared ancestors lived. A genetic link to Tianyuan does not establish a journey from Bulgaria to China.

For the coastal reconstruction, a durable centre of exchange could supply multiple dispersals even as the people using an inland cave changed. An inland network could do that too. The useful constraint is that a history must accommodate these crossing relationships early enough, alongside the [Ranis chronology](RANISCLOCK.md). The genetic data here provide no measure of maritime technology.

## Reproduce

Run `sh replay_bacho.sh` here with curl, uv and Lean via elan. The [script](replay_bacho.sh) retrieves the supplement into temporary storage. [Python](bacho.py) checks its hash, reads Tables S5.8–15, rejoins split labels and minus signs, and treats Yana_old2 as the corresponding Yana column, checked against the reverse table. [All reference contrasts and thresholds](bacho.txt) · [tests](test_bacho.py) · [Lean](Bacho.lean). Lean checks that a reversal of comparable scores can occur with one score fixed. It makes no claim that the published Z scores share a scale.
