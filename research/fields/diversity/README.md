# Can contemporary variation locate a Pleistocene population source?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fdiversity%2FREADME.md). Please use public evidence only.

[Could a Southwest Asian hub have shaped the Out of Africa signal?](OOAHUB.md)

[Oakhurst continuity across a change in stone technology](OAKFLOW.md)

[How strongly could the branches separate two ancestral habitats?](ROUTES.md)

[Did the lineages split before the crossing to Sahul?](LANDFALL.md)

[Table 1](https://doi.org/10.1093/molbev/msaa140) describes 25 genomes in five equally sized samples. All 18 percentages for novel sites, singletons and non-singleton novel sites round correctly using the filtered SNP count in the corresponding column. A singleton within a sample can recur elsewhere. Summing the singleton columns would change its definition.

## A constraint on shared variation

The five lists contain 52,825,539 entries against a pooled 18,637,959 sites. If each list counts sites once within that catalogue, a site on fewer than three lists contributes at most two entries. Every other site adds at most three beyond that allowance. So at least (52,825,539 − 2 × 18,637,959) / 3 = **5,183,207 sites** occur on three or more lists. [Lean](Real.lean) allows even zero appearances. Check common site filters before using the bound. It concerns variant presence. Allele frequencies, identity by descent and the geography of the ancestral population require other data.

## Which diversity difference survives masking?

Table 1 genomic heterozygosity per million positions is 1,273 (Karretjie), 1,266 (Nama), 1,275 (|Gui ‖Gana), 1,263 (Ju|’hoansi) and 1,291 (!Xun). Their mean rounds to 1,274. These are sample summaries with five individuals each. The same table's variable-site estimates use a different denominator.

The separate comparative analysis on p. 2945 starts at **1,154** against 1,079 for four other African samples. Masking segments attributed to recent admixture gives 1,106. The gap falls from 75 to 27 per million, a 64% reduction. The paper reports a residual Wilcoxon p of 0.013. Mixing Table 1's 1,274 with the masked estimate would inflate the change. The aggregate comparison supplies no ranking by ancient shore distance.

For a deliberately simple sensitivity check, restore hypothetical past losses in diversity to both masked-comparison values. The ordering reverses exactly when the comparator lost over 27 more per million. This identity supplies a threshold for a demographic model to test. The paper does not estimate those losses.

## Which dates did the model estimate?

In the [structured stem study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10208968/), Table 1 gives 60 thousand years for Mende versus East Africans and 50 thousand for East Africans versus British in both fits. The methods fix those dates and the 1.5% Neanderthal contribution at 45 thousand years. Counting the repeated dates as two genetic confirmations would be circular. When freed, the two splits move 10–15 thousand years later. The authors discuss sampling a single non-African population and limited modelling of return migration. They report that the older African structure is comparatively stable.

The fitted stem divergences themselves differ by 469 thousand years (1,692 versus 1,223 thousand). These concern connected ancestral populations. They cannot date the emergence of the species. [The broader synthesis](https://doi.org/10.1038/s41586-021-03244-5) distinguishes African origins of present diversity from later expansion. Uncertainty over a single birthplace or departure date leaves substantial support for African origins.

A test of manuscript 97 needs dated samples spanning reconstructed productive margins and inland waters. Fit both directions of movement and a connected network with no lasting source. Compare predictions for held-out ancient genomes, including allele sharing and the timing of gene flow. A present-day sample's location cannot substitute for its ancestors' location.

One GPT extraction checked the percentages. A separate GPT read agreed on SNP counts and genomic means and challenged the nesting assumption. Independent-system review and reanalysis of sequence data remain open.
