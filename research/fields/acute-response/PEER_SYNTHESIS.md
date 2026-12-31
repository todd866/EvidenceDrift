# Which version of peer support did the review measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_SYNTHESIS.md). Please use public evidence only.

[White et al.](https://doi.org/10.1186/s12888-020-02923-3) report benefits for empowerment and recovery. [Python](peer_synthesis.py) reconstructs both figures with Hedges g, inverse variance and DerSimonian–Laird heterogeneity. All substitutions below are sensitivity analyses. None recovers the missing trial data.

## Patient activation at the wrong visit

[Figure 4](https://openaccess.city.ac.uk/id/eprint/25256/1/White2020_Article_TheEffectivenessOfOne-to-onePe.pdf#page=15) gives 42.7% weight to the Chinman study. Both means and SDs match the **baseline** row of [Table 2](https://scholarworks.indianapolis.iu.edu/bitstreams/e0e5a18f-d3aa-4596-8362-ba79f1e98984/download#page=17), 39.31 (5.41) and 39.09 (5.37). The post values are 40.34 (5.50) and 38.76 (5.01). The review uses 122 and 116 from the column headers despite footnote 4 giving 66 for the peer arm on this measure. Its [methods](https://openaccess.city.ac.uk/id/eprint/25256/1/White2020_Article_TheEffectivenessOfOne-to-onePe.pdf#page=5) specify longest follow-up.

| Four-study empowerment analysis | SMD (95% CI) |
|---|---|
| Printed inputs | 0.227 (0.036 to 0.419) |
| Substitute post values only | 0.334 (0.160 to 0.508) |
| Also use footnote n = 66, leaving control n = 116 | 0.341 (0.154 to 0.528) |
| Omit Chinman | 0.365 (0.128 to 0.602) |

These reproduce the independent-person weighting convention. The trial randomized six teams. The review explicitly groups patient activation, general self-efficacy and empowerment. An effect on that collection cannot by itself establish more control over treatment decisions.

## Recovery combines a baseline imbalance with an impossible SD

[Figure 3](https://openaccess.city.ac.uk/id/eprint/25256/1/White2020_Article_TheEffectivenessOfOne-to-onePe.pdf#page=14) gives Chinman 38.5% weight. [Table 2](https://scholarworks.indianapolis.iu.edu/bitstreams/e0e5a18f-d3aa-4596-8362-ba79f1e98984/download#page=16) shows the peer arm ahead by 6.70 before follow-up and 5.14 at follow-up. The review uses the latter gap. The trial's hierarchical group-by-time test gives p = .56. An endpoint difference and a difference in improvement can have opposite signs. The script's gap-change substitution holds endpoint SDs fixed for illustration only. Paired covariance and team effects are required for proper uncertainty.

[AcademicAudit](https://academicaudit.site/audits/clin-pmc6083437/) previously flagged the Johnson trial's control SD. The [Lancet paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6083437/), [NIHR report](https://njl-admin.nihr.ac.uk/document/download/2028902#page=72) and White Figure 3 all show 58 (70) at 18 months. The [22-item QPR](https://doi.org/10.1080/17522430903553495) spans 0–88. Every score lies within 44 of midpoint. Centering on the sample mean minimizes squared deviations, so sample SD cannot exceed 44√(n/(n−1)) ≤ 62.23. [Lean](PeerSynthesis.lean) verifies the rounding exclusion given the midpoint bound. The trial's primary readmission result is a different outcome.

Approximate a design effect of 1 + (238/6 − 1) × ICC on Chinman's sampling variance. Each cell is the pooled recovery SMD (95% CI). ICC values and substitute SDs are assumed, with 13 drawn from the other arm and 16 from four months. The actual team sizes, ICC and valid control SD remain unresolved.

| Johnson SD | ICC 0 | ICC .01 | ICC .05 |
|---|---|---|---|
| 70 as printed | .215 (.008, .423) | .207 (−.005, .418) | .182 (−.035, .400) |
| 13 | .254 (.092, .416) | .246 (.075, .418) | .232 (.044, .421) |
| 16 | .247 (.085, .409) | .238 (.067, .410) | .222 (.034, .411) |

Omitting Chinman yields .165 (−.147, .477). Omitting Johnson yields .331 (.116, .546). Neither is a preferred correction. The erroneous SD appears to attenuate the finding in the scenarios tested.

## Two different denominators for exactly the same scores

[Chien Analysis 1.15](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=110) and White Figure 4 give identical Mahlke GSE means and SDs. Chien reports n = 114/102 and calls the difference clear. White uses 74/54. Keeping the raw scale throughout, 2.20 (0.35, 4.05) becomes 2.20 (−0.24, 4.64). Lean verifies zero inclusion by squared inequalities. Neither denominator is independently established as the effective model sample. [Mahlke](https://pubmed.ncbi.nlm.nih.gov/28364685/) used a repeated-measures analysis. For [GAF](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=119), replacing randomized n with 86/61 implied by medium-term retention takes 4.10 (0.34, 7.86) to 4.10 (−0.57, 8.77). Retention need not equal scale availability.

## Retention checks

[Analysis 1.23](https://pure.hud.ac.uk/ws/files/16444837/Chien_et_al_2019_Cochrane_Database_of_Systematic_Reviews.pdf#page=118) reproduces for all six medium-term rows, RR .665 (.506, .874), Q 5.42. The two largest rows supply 86.1% of printed weight. The [Dutch thesis flowchart](https://pure.uvt.nl/ws/portalfiles/portal/1330478/van_Gestel_recovery_15-06-2011.pdf#page=65) gives 126/170 and 103/167 observed at six months, against 126/168 and 107/165 implied by the review. Substitution gives .649 (.503, .838). The thesis may differ from the journal analysis. [Castelein](https://pure.rug.nl/ws/files/6719354/Castelein_2008_Acta_Psychiatr_Scand.pdf#page=4) confirms four and five dropouts in the long-term row. Other original flow counts remain to be checked. The six-row reproduction tests arithmetic only.

PDF SHA-256 values for White and Chinman respectively are 66a479961c2044269babe149ee7146ab98705a3de72836e0d6a30d7d96b11dc0 and e9ccb646d75c2edd17fc6be6d419acd206c45305dd276f22edb22623dac5d0ac.

[What reaches an alcohol guideline and a machine-readable evidence search?](PEER_TRANSFER.md)
