# Did fewer severe injuries go without a team?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fntr.md). Please use public evidence only.

The Norwegian National Trauma Registry recorded a fall in undertriage between 2023 and 2024. Its system for finding missed patients changed too. A hospital that searches the records of people who arrived without a team can discover severe cases no one previously counted. Better surveillance can make a hospital look worse.

## Three ways of counting the same years

| Reporting population | 2022 | 2023 | 2024 |
|---|---:|---:|---:|
| As originally summarised | 258/1,343 (19.2%) | 254/1,060 (24.0%) | 229/1,042 (22.0%) |
| Reconstructed annual panels | 233/1,025 (22.7%) | 264/1,102 (24.0%) | 229/1,042 (22.0%) |
| Same 20 hospitals across three years | 208/946 (22.0%) | 185/904 (20.5%) | 177/906 (19.5%) |
| Same 23 hospitals in final two years | — | 226/1,013 (22.3%) | 224/1,032 (21.7%) |

The outcome is a recorded severe injury without team reception at first hospital. Fixed panels hold hospital identity constant. They allow referral patterns, patient characteristics, centre volumes and search intensity to vary. The comparisons are descriptive and have different target populations. None estimates a treatment effect.

**2022 to 2023.** The annual panels show a rise of 1.22 percentage points. The three-year panel shows a fall of 1.52 points. To avoid selecting on future reporting, we also took the 23 hospitals common to just these two years. The rate falls from 223/988 to 194/936, a drop of 1.84 points. These are different sites from the 23 common to 2023 and 2024.

**2023 to 2024.** The hospital tables show a fall of 1.98 points. Six departing hospitals contributed 38/89 and two entrants contributed 5/10. Restricting to the common hospitals leaves a 0.60 point fall. The difference is 69.5% of the original decline under this particular decomposition. This fraction describes the published numbers. It cannot identify how much care improved.

Apply each common hospital's own rate to fixed severe-case weights. The change is −0.66 points at 2023 weights and −0.09 at 2024 weights. Removing Ålesund alone changes the pooled common comparison to 207/971 versus 216/1,002, a small increase. We tried all 23 omissions. This is a sensitivity check, with no reason to remove that hospital.

[Lean](Ascertainment.lean) proves the count comparisons and a tipping condition. If the 2023 counts stay fixed, let x be additional previously absent severe misses in 2024 and y be severe records reclassified from team to no team. The decline in the 23 hospitals disappears exactly when 787x + 1,013y ≥ 6,320. Nine newly found misses or seven reclassifications suffice. This measures fragility. There is no evidence that these exact changes occurred.

## What the registry itself found

* [2022, printed pp 5, 33–35](https://nkt-traume.no/wp-content/uploads/2023/09/Arsrapport-NTR-2022.pdf#page=34). The report already warns about incomplete searches. Its successor acknowledges that the headline included hospitals without systematic searches. Removing the eight named nonsystematic sites (8/174), five unfinished sites (17/135) and Flekkefjord (0/9, lost trauma function) reproduces 22.7%. This is a reconstruction of the revised percentage. The correction does not give a site-by-site key. A site with zero cases remains in the panel and has no weight.
* [2023, pp 8, 73–75](https://nkt-traume.no/wp-content/uploads/2024/10/Arsrapport-for-2023-26.09.2024.pdf#page=74). Table 7 and Figure 55 support a different count pair from the summary. Their difference is 10/42. Both Ringerike and Telemark have that pair, so subtraction cannot tell us whether a site was dropped. The 830 team and 264 no-team entries leave eight of 1,102 unallocated, seven in Hamar and one in St. Olav. We use the published no-team counts and denominators. The figure caption says ISS >16 while Table 7 uses ≥16. The table threshold matches the adjacent years. An unreported coding change would compromise comparability.
* [2024, pp 62–63](https://nkt-traume.no/wp-content/uploads/2025/09/Arsrapport-for-2024-01.09.2025.pdf#page=62). The registry lists 13 sites without systematic year-round searches and omits them from this indicator. The 25 included sites account for 1,042 of 1,330 severe cases in the narrative. Leaving the other 288 unrestricted gives a conditional recorded-cohort range of 17.2–38.9%. This assumes nested populations, ignoring possible timing exclusions. It is neither a confidence interval nor a bound on unregistered injuries. The available information is richer than this deliberately weak bound.
* [2024, pp 73 and 96](https://nkt-traume.no/wp-content/uploads/2025/09/Arsrapport-for-2024-01.09.2025.pdf#page=73). Inverting each site percentage to one decimal gives 1,331 severe cases across 9,714, one more than the narrative. All 25 published undertriage site denominators match their reconstructed severe counts. If the overtriage panel used identical populations and exhaustive severity and team categories, two sites would fail reconciliation, Hamar by five and Molde by two. Linkage, timing, missing status and eligibility need checking before interpreting any residual. The undertriage caption excludes arrivals after 48 hours.
* [2024, p 117](https://nkt-traume.no/wp-content/uploads/2025/09/Arsrapport-for-2024-01.09.2025.pdf#page=117). The local improvement account for Gjøvik reports 28, 19 and four undertriaged patients across these years. The national tables yield four, four and four. The first year's search was unfinished. A broader local definition is possible. Obtain both inclusion rules and dates before attributing a fall to care. The report explicitly interprets increased detection in Hamar/Elverum as evidence of systematic searching.

## Institutional decisions and evidence

Norway's registry adopted undertriage as a quality indicator in April 2024 and declined to assign a numerical benchmark to its definition. On [pp 95–97](https://nkt-traume.no/wp-content/uploads/2025/09/Arsrapport-for-2024-01.09.2025.pdf#page=95) it questions whether a retrospective injury score can judge an activation made from symptoms at the time. This is direct evidence of an institution recognising the limitations of its own metric. The 2026 Norwegian evaluation postdates this decision.

[Sweden's national guidance, 2026, pp 9 and 14](https://wp.lof.se/wp-content/uploads/Nationella-traumalarmskriterier-2026.pdf#page=14) includes both Swedish studies and the 2022 multicentre comparison in its bibliography. It discusses removing rollover alone and retaining ejection and prolonged extrication. A bibliography entry cannot identify which estimate drove a decision. The [Norwegian replay](nordic.md) cannot resolve actual cancellations from first-priority codes alone. The [Tromsø study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5000402/) allows overlapping criteria but publishes marginal counts, insufficient to replay individual fallback decisions.

Source rows · [Reconstruction](ntr.py) · [Tests](test_ntr.py). Names are harmonised across reports. Blanks mean absent from the particular panel. Counts were transcribed from the original tables and figures. PDF hashes protect version identity and the tests check arithmetic, not transcription against the images.

[Who disappears when a registry raises its threshold?](visibility.md) follows a council agenda item to a published analysis of the affected patients.
