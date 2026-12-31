# Which countries are in the fertility cost average?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fart_cost_units.md). Please use public evidence only.

[Njagi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10029849/) assembled 26 studies covering 17 countries. Their [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10029849.1/hoad007_supplementary_data.docx) gives 29 country-study cost rows in Table SIV. Applying the printed WHO region labels to those rows does not reproduce the regional means in the results.

| Direct medical cost as a percentage of GDP per capita | Reported mean | Mean using SIV labels | Mean after two reassignments |
|---|---:|---:|---:|
| Africa | 227.7 | 232.6 | 227.7 |
| South-East Asia | 327.2 | 358.0 | 327.2 |
| Eastern Mediterranean | 32.1 | 55.8 | 32.1 |

**Sudan moves from Eastern Mediterranean to Africa and Vietnam moves from Western Pacific to South-East Asia.** That is the only match among 2,245 assignments moving at most two whole countries across the five existing labels. We searched after noticing the pattern, using equal row weights and allowing half a tenth of a percentage point either way. These moves are geographically intelligible. They change the operational definition of region and leave no separate Western Pacific observations. They do not establish how the authors actually computed the means.

## How much does one source matter?

South-East Asia in the reconstructed grouping contains four Indian estimates, two Vietnamese and one Bangladeshi. Its mean is 327.2%, its median 230.9% and its equal-country mean 494.6%. Omitting Bangladesh reduces the row mean to **207.1%**, below Africa's 227.7%. This is a sensitivity check. Removing a country changes the population.

The Bangladesh entry is 1,047.9% of GDP per capita. Table SIII uses the midpoint of a €2,000–6,000 range for high-tech fertility treatment in a qualitative study. The [earlier economic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC3987499/) also describes life histories and this range. A midpoint need not estimate the average price paid for a single IVF cycle. The low Indian entry includes minimal stimulation. Variation in the treatment package matters as well as local prices.

The claim that a cycle costs more than GDP per capita in a majority of countries holds for 10 of 17 countries using within-country means. Eight exceed that threshold in every row. India and Vietnam straddle it. Figure 2 reproduces using the 29 PPP cost and GDP values (Pearson r = −0.31425, nominal p = 0.09687). Replacing cost with cost/GDP yields r = −0.66122. The second comparison places GDP on both axes. It does not independently confirm a price mechanism. Repeated countries and studies limit the independence assumption behind the nominal test.

## What reached WHO communications?

[WHO's 2023 release](https://www.who.int/news/item/04-04-2023-1-in-6-people-globally-affected-by-infertility/) refers to the review and describes IVF costs frequently exceeding average annual income. Table SIV has 21 of 29 ART cost estimates above that benchmark. Its footnote marks 19 rows as lacking income for the study year. Six of the ten marked as contemporaneous exceed the benchmark. The subset differs in composition, so the contrast cannot estimate the effect of mismatched years.

[WHO's 2025 guideline announcement](https://www.who.int/news/item/28-11-2025-who-issues-first-global-guideline-on-infertility) mentions double average annual household income in some settings. The announcement alone does not establish this review as its source. GDP per capita, mean annual income and household income cannot be exchanged without knowing who is in each denominator. A count of study estimates above an income benchmark cannot identify the proportion of households unable to pay. That requires a price distribution linked to household resources, financing and treatment access. No change to a guideline recommendation was established.

[Reconstruction](art_cost_units.py) · All groupings and weights · [Citation context](citation_scope.md)

[Checking the highest cost against the primary expenditure tables](art_cost_source.md)
