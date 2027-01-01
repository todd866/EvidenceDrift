# Did the earliest modern humans in Eurasia already show a western Neanderthal lead?

> **Working analysis of archived preprint tables · open for review.** AI-assisted arithmetic and density reconstruction. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Early%20Neanderthal%20matches). A comparison with the final supplementary workbook and a breakdown by site would help most.

[Can uneven DNA evidence imitate a second source?](NEANDMIX.md)

**Yes, in the fitted averages. The earliest group also has the strongest Altai signal of all 14 groups.** Both observations matter for a history in which different communities expanded, met Neanderthals, then left unequal numbers of descendants.

[Iasi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184710/) group early remains from places including Oase, Bacho Kiro, Zlatý kůň and Ust’-Ishim. Their journal article describes unusual matches in this group and a component of about 6% more distant from Chagyrskaya. I could retrieve the [preprint workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-2.xlsx) and [methods, pp. 14–16](https://pmc-oa-opendata.s3.amazonaws.com/PMC11118355.1/media-1.pdf#page=14). The journal refers to Tables S15–S17 where the preprint uses S14–S16. All numerical checks below apply to **preprint version 1**. I could not verify the final supplement or retrieve the [Dryad tract files](https://doi.org/10.5061/dryad.zw3r228gg).

## Which genome wins?

The authors modelled the proportion of uniquely assigned segments that match each reference best, accounting for data type and site selection. Here are posterior means from Table S16, in percent. Chagyrskaya is a Siberian genome related to western Neanderthals. Its separate category matters.

| Group | Vindija | Altai | Chagyrskaya | Denisovan | Vindija minus Altai |
|---|---:|---:|---:|---:|---:|
| Early out of Africa | 42.77 | 36.43 | 20.58 | 0.21 | 6.34 |
| West Eurasian comparison | 44.29 | 29.92 | 24.48 | 1.31 | 14.37 |
| Ancient East Asian | 42.18 | 26.43 | 29.88 | 1.51 | 15.76 |
| Pre-glacial-maximum western hunter-gatherers | 48.09 | 26.88 | 24.07 | 0.96 | 21.21 |

Vindija leads in all 14 population rows. The early lead is the smallest. Transferring 3.18 percentage points directly from Vindija to Altai would reverse it. This is a sensitivity calculation. We lack the joint posterior draws needed to measure uncertainty in this ranking directly.

The clearest shift against the West Eurasian comparison is **more Altai matches**. The difference is +6.51 points with a reported interval of +1.48 to +11.52. The Vindija difference is −1.52 points with an interval of −6.28 to +3.70. In the broader grouping the Altai difference is +8.10 points against West Eurasia, Central Asia and Siberia. All 64 printed differences reproduce as group minus comparison, the reverse of the subtraction described on page 16. The authors' verbal interpretation of increased Altai affinity agrees with the table.

These are shares of best matches. They cannot be read as fractions of the whole genome inherited in Croatia or Siberia. A theory in which later movement created the entire western lead has to explain why it appears so early. A theory of an unchanged mixture has to explain the higher early Altai share. Limited sampling, unusual recent contacts at particular sites and differential survival could all contribute. The groups are not a sequence of direct ancestors. The [living-genome analysis](NEANDTIES.md) used different references and scoring, so a change in its ratio cannot date population replacement.

## Does a second fitted component produce a second peak?

Table S14 asks a different question about similarity to one reference, Chagyrskaya. It requires at least 15 informative positions and a match rate of at least 0.3. The captured early specimens come from Bacho Kiro and Oase. The two sequencing methods do not provide independent repeats on the same set of people.

![Reconstructed match densities and enlarged lower tails](neandearly.png)

| Early data | Segments | Lower component | Weight needed for two peaks at fitted separation | Peaks |
|---|---:|---:|---:|---:|
| Captured | 228 | 5.91% | >8.04% | 1 |
| Shotgun | 116 | 0.95% | >0.38% | 2 |

The orange area shows the lower component. In the captured sample it creates a shoulder. The small shotgun peak carries roughly one segment's worth of fitted weight. Neither result establishes the number of source populations. The plotted curves reconstruct the fitted parameters, without access to the observed histogram. The journal's description of bimodality could refer to a histogram or a revised fit.

For two normals with equal standard deviation, write d for the difference between their means in standard deviations. At a transition between one and two peaks both first and second derivatives vanish. In units measured from the lower mean this gives z(d−z) = 1. For d > 2 use the smaller root z. The lower critical odds are (d−z)/z times exp(dz−d²/2). Two peaks require the smaller mixture weight to exceed the corresponding probability. A separate count of local maxima on a grid from 0.3 to 1 agrees for all 18 fits.

## Which test reproduces the table?

Page 14 specifies a chi-square reference with one degree of freedom. All 18 tabulated p-values agree to absolute error below 0.00000001 with **three** degrees of freedom, using the printed likelihood ratios. Five tiny negative ratios give a right-tail probability of one. For the early shotgun row the two conventions give 0.00575 and 0.05436 respectively. The captured row gives less than 0.000001 either way.

Neither conventional reference is automatically valid. If there is only one component, the second mean can be unidentified. A useful calibration would simulate a single population with the original marker counts and filters and refit both models. The arithmetic discrepancy leaves the separate four-reference comparison intact.

## Reproduce

Run `sh replay_neandearly.sh` here with curl, uv and Lean via elan. The [analysis](neandearly.py) verifies the archived workbook hash. [Report](neandearly.txt) · [tests](test_neandearly.py) · [Lean checks](NeandEarly.lean). Lean checks only the lead and transfer inequalities allowing for rounding.
