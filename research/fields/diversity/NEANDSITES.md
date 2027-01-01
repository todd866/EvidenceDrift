# The same cave records two different patterns of ancestry

> **Working reanalysis · open for review.** AI-assisted comparison of three archived matrices. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Bacho%20Kiro%20segment%20correlations). More genomes from the interval between these occupations would help distinguish local continuity from changes in who used the cave.

[How far did the stone at Bacho Kiro travel?](BACHOFLINT.md)

**All three early people from Bacho Kiro show greater similarity to the eastern comparison groups in where they carry Neanderthal DNA. The later person shows greater similarity to the western groups.** The same reversal appears in broader allele sharing. At this site, a change in the distribution of Neanderthal ancestry can travel with a change in human population history. It would be premature to infer a new local encounter with Neanderthals from that change alone.

[Hajdinjak et al.](https://doi.org/10.1038/s41586-021-03335-3) place the early individuals around 46,000–43,000 years ago and the later individual around 35,000 years ago. Our [earlier analysis](BACHO.md) compared their relationships to Tianyuan in China and Kostenki in Russia. Here we use [Iasi et al.'s archived preprint workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-2.xlsx), including all 169 labels shared by Tables S7, S9 and S10. The final journal workbook remains unverified.

![East minus west differences for the six early samples and the later Bacho Kiro person](neandsites.png)

The eastern and western labels are the study's EAS and WEur clusters. Tables S1 and S8 link them to 37 and 36 present-day population labels. Each label gets one vote. The plot shows differences in average similarity, with separate scales. The first measure correlates where inferred Neanderthal segments occur along the autosomes. The others measure shared genetic drift using outgroup f3 on two marker panels. The second panel of markers was designed to study archaic admixture. These measures share data and ancestry.

## How often does the direction reverse?

Take one eastern and one western reference. Require all three early Bacho Kiro people to score higher with the eastern reference and the later person to score higher with the western one. We count strict inequalities.

| Measure | Pairs meeting all four comparisons out of 1,332 |
|---|---:|
| Neanderthal segment correlation | 1,215 |
| 1240k allele sharing | 1,103 |
| Archaic array allele sharing | 1,291 |
| All three together | **1,042 (78.2%)** |

The joint fraction ranges from 77.6% to 80.5% when deleting one label. Even deleting any 20 leaves a majority. Each deletion removes at most 37 pairs and there are only 290 failures to start with. The same direction holds for Tianyuan versus Kostenki on all three measures. The 1,332 comparisons reuse the same four people and many related references. They measure sensitivity to reference choice. They cannot supply 1,332 independent observations of migration.

## Does one later person explain the result?

Replacing the later person with each of the ten other ancient samples in the same pre-glacial-maximum western hunter-gatherer cluster gives 889–1,125 joint reversals. The eastern affinity of the three early people looks distinctive against a broader set of western samples. These substitutes cannot tell us how common the later pattern was at Bacho Kiro.

We also subtract the later person's similarity from each early person's similarity to every one of the 111 present-day groups. Across these groups the changes in segment correlation track the changes in 1240k allele sharing closely (r = 0.916–0.936). Restricting to the eastern groups gives 0.710–0.749 and restricting to western ones gives 0.627–0.696. The broad east–west division contributes to the striking full-panel result.

The mean of the three correlations ranks only 35th out of 52 when we try every ancient comparator outside the six earliest samples. A shared comparator can induce agreement in both differences. This high correlation says little about a special connection between cave occupations.

## Why the earliest samples deserve separate treatment

[Iasi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184710/) report a correlation around 0.78 and an early average around 0.05. The [analysis code](https://github.com/LeonardoIasi/Neandertal-ancestry-through-time/blob/c40fef4b488cc17ddf689e9a7841270b4f5b5be6/Analysis/Script_Figure_2_Analysis_of_Spatiotemporal_patterns_of_Neandertal_Ancestry.Rmd#L1555-L1594) helps separate the quantities.

* Across the complete matrix, segment correlations track 1240k allele sharing with r = **0.780**.
* Across the six early rows, the average segment correlation is **0.049**. Applying the first calculation to those rows gives **0.551**. The rows include each early pair in both directions. Comparisons sharing a person are dependent, which complicates a t test on individual matrix entries.
* Among the three early Bacho Kiro people the pairwise segment correlations are 0.134–0.206. The twelve pairs spanning different early sites average 0.040 and reach at most 0.067. The three highest values all come from one cave.

The six people include Oase, Ust’-Ishim and Zlatý kůň. Their profiles differ in the plot. A single early average hides this structure. The matrices include all inferred Neanderthal segments, so we cannot tell whether the [small component of unusually poor Chagyrskaya matches](NEANDTAIL.md) is shared across sites or driven by a few long segments. A comparison after removing recent tracts would help.

For the Southwest Asian hub hypothesis, this shows how a downstream site can contain quite different connections at different times. Later sampling alone would miss the earlier eastern affinity. Neither the route into Europe nor the location of an earlier hub follows from these comparisons.

## Reproduce

Run `sh replay_neandsites.sh` here with curl, uv and Lean via elan. The [analysis](neandsites.py) checks the source hash, aligns rows and columns by name and verifies symmetry. [Report](neandsites.txt) · [independent pair and triangle tests](test_neandsites.py) · [Lean checks](NeandSites.lean). Lean verifies the deletion and separation bounds given the counts and rounded values. No genome sequences were processed.
