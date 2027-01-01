# How many independent studies support ear stimulation for depression?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAURICULAR.md). Please use public evidence only.

Removing one nested imaging report changes the headline Hamilton depression result from −4.23 points (95% interval −7.15 to −1.31) to **−3.18 (−8.13 to +1.78)** using the review's random-effects method. Three other apparent two-study syntheses reduce to one nonrandomised comparison apiece.

The [2018 review by Wu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6314717/) reached [page 162 of the German depression evidence supplement](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf#page=162). We followed it after finding [sign errors](INTERVALTRAIL.md). The supplement explicitly treats this procedure as experimental. We have no evidence of changed clinical advice.

## Match the reports before pooling

A [later systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10972554/) already identified the overlap. [Tu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5930128/) describe an imaging study nested in ChiCTR-TRC-11001201 and cite [Rong et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828906/) as its clinical report in reference 26. Rong used sequential nonrandomised cohorts. The other report, [Hein et al.](https://pubmed.ncbi.nlm.nih.gov/23117749/), combines two randomised add-on pilots at two weeks. Rong compares groups at four weeks.

Wu's Figure 2 assigns 42.9% weight to Rong and 31.0% to Tu. The 222 observations in its total cannot be assumed independent. The public reports establish nesting without identifying exactly which participants appear in both endpoint analyses. We retain the parent report and omit the substudy rather than assume zero covariance.

## Reconstruct the forest plots

The [calculation](auricular.py) reproduces all five published means and interval endpoints to displayed precision from the plotted arm means, standard deviations and counts. Differences are active minus sham at follow-up. Lower scores favour stimulation. These calculations do not reproduce Rong's adjusted change model.

| Hamilton depression analysis | Mean difference | 95% interval | Two-sided P |
|---|---:|---:|---:|
| As plotted, random effects | −4.23 | −7.15 to −1.31 | 0.0045 |
| Substitute Tu manuscript data, still nested | −4.21 | −7.13 to −1.28 | 0.0049 |
| Omit Tu, random effects | −3.18 | −8.13 to +1.78 | 0.209 |
| Omit Tu, common effect | −4.46 | −6.20 to −2.71 | <0.001 |
| Randomised report alone | −0.30 | −4.36 to +3.76 | 0.885 |

Only two report estimates remain after removing Tu. DerSimonian–Laird heterogeneity estimation is unstable here. The common-effect calculation gives greater weight to the larger nonrandomised comparison and assumes the same underlying effect despite different designs and follow-up. Neither model establishes absence of benefit.

For self-rated depression, clinician-rated anxiety and self-rated anxiety, dropping Tu leaves Rong alone. Using Wu's denominators, the respective differences are −10.80, −0.80 and −6.50. Only the middle interval includes zero, as in the review. The Beck depression result already came from Hein alone and favoured stimulation (−10.30, −18.10 to −2.50), unlike its inconclusive Hamilton comparison.

## Two further checks on who was measured

* Tu reports 20 active and 21 sham at baseline with three and two departures respectively. That gives 17 and 19 completers. Wu plots 17 and 20. Tu's manuscript gives sham Hamilton 23.16 (SD 4.65), versus 23.2 (4.53) in Wu. The source of the difference remains unresolved. Substitution alone barely changes the pooled estimate.
* Rong reports 148 week-four completers across three hospitals. Wu uses 88 active plus 60 sham, all 148, but the active means in four plots match the two-hospital column of Rong Table 2. Hospital three had only active treatment. For Hamilton depression the two-hospital mean was 15.2, the third hospital mean 21.5 and the combined mean 16.0.

Assuming 88 active completers, common denominators across the four scales, ordinary weighted means and rounding within 0.05, only 10–12 third-hospital participants satisfy all four sets of means. This is a compatibility bound. It cannot recover the actual roster. Substituting 76–78 active participants for the two-hospital result leaves the random-effects estimate near −3.17 after dropping Tu. Using the all-hospital mean and SD with 88 gives −2.83 (−6.98 to +1.31), at the cost of including an unmatched site.

The strongest change comes from distinguishing a new publication from a new experiment. Counting papers also obscures a separate issue here. One randomised report yields different impressions depending on which depression scale is used.
