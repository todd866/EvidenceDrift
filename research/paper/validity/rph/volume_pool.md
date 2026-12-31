# What does the estimate attached to 240 compare?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fvolume_pool.md). Please use public evidence only.

The [2018 meta-analysis](https://pubmed.ncbi.nlm.nih.gov/30086069/) associates high volume with lower in-hospital mortality. Its abstract places 240 beside an adjusted odds ratio of 0.85. [Figure 3 and Table 1](https://pure.rug.nl/ws/portalfiles/portal/1084348786/The_volume-outcome_relationship_in_severely_injured_patients_A_systematic_review_and_meta-analysis.pdf#page=8) show why the estimate cannot tell us what happens when a hospital crosses 240.

## How an existing rule shaped the evidence

An [earlier US verification document](https://lern.la.gov/wp-content/uploads/Level_1.pdf#page=1) lists alternatives including 1,200 trauma admissions, 240 severe admissions or an average of 35 severe cases per trauma panel surgeon. These count different things. A [Dutch insurer document](https://gezondezorg.org/files/Spoedzorg-kwaliteitsvisie-ZN.pdf#page=18) already proposed 240–480, favouring the upper end. The 2018 review selected comparisons near an existing benchmark. Its discussion attributes the number to US criteria and invokes research on coronary procedures and surgical regionalisation (references 7–9). Those citations do not supply a trauma-specific derivation. The exact original calculation and route into Dutch policy remain unresolved.

The [Dutch parliamentary record](https://zoek.officielebekendmakingen.nl/kst-29247-393.html) documents a real consequence of choosing the counting unit. In 2021 two Amsterdam locations fell short separately and cleared the rule together. The response also documents separate discussions over the direct-transport target. The [national registry audit](volume.md) covers the following three years. We have no evidence that this meta-analysis determined the policy.

## Replaying the published comparison

The [accepted manuscript, PDF page 34](https://eprints.whiterose.ac.uk/id/eprint/139023/3/FullArticle-1.pdf#page=34) and journal figure agree. We transcribed 10 unadjusted rows from eight studies and five adjusted rows from four studies. Two adjusted rows are separate centre strata in one paper (journal reference 18, also listed as 33 in the accepted manuscript). The code uses journal numbering. [Study 17](https://pubmed.ncbi.nlm.nih.gov/19430234/) compares Level I and II hospitals. The review gives group averages of 110 and 36 severely injured patients annually. Neither mean reaches 240. Individual hospitals may exceed it. The comparison mixes resources, staffing and designation with volume.

| Random-effects analysis | Odds ratio (95% CI) |
|---|---:|
| All crude rows, 222,418 entries | 1.004 (0.919–1.096) |
| Crude, only labels also in adjusted plot | 0.941 (0.837–1.057) |
| Adjusted, all five rows | 0.849 (0.763–0.945) |
| Adjusted, without designation comparison | 0.862 (0.763–0.973) |
| Adjusted, all five, modified Hartung–Knapp | 0.849 (0.726–0.993) |
| Adjusted, without designation, modified Hartung–Knapp | 0.862 (0.698–1.064) |

The crude-to-adjusted shift involves a change in included studies. Matching labels cannot guarantee identical patients, contrasts or adjustment sets. The [three-category study](https://pubmed.ncbi.nlm.nih.gov/20701925/) distinguishes medium and high volume. The [New York analysis](https://pubmed.ncbi.nlm.nih.gov/21825936/) examined several volume definitions. Omitting the designation comparison still leaves broad group contrasts. No row here estimates the local effect of moving from 239 to 240.

[Reconstruction](volume_pool.py) uses the Mantel–Haenszel centre for crude heterogeneity and inverse variance for adjusted results, with moment estimates of between-row variance. Both Q statistics reproduce (55.73 and 7.12). The sensitivity uses the same weights with residual scale floored at one and a t interval with rows minus one degrees of freedom. [Matrix replay](test_volume_pool.py) checks both intervals. As in the plot, strata are treated as independent. Shared registries and centre effects could undermine that assumption. The effective number of independent sources is uncertain.

Removing any one study from the original adjusted pool retains an upper normal limit below one. After excluding designation, removing study 15 as well gives 0.858 (0.686–1.074). These are exploratory sensitivity checks. The direction is stable and the precision depends on which comparisons and uncertainty method are accepted.

The review found only three surgeon-volume studies and no clear association. Hospital caseload, individual exposure, team familiarity and the quality of supervision remain distinguishable hypotheses. A site-level association cannot choose among them.
