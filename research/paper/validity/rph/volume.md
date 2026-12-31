# Why 240?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fvolume.md). Please use public evidence only.

The Dutch trauma registry draws a line at 240 severely injured patients per year per site (ISS ≥16). The 2022 agreement predates the [2023 scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10455163/). The review cannot have caused the earlier decision. It gives us a way to compare the precision of the rule with the evidence subsequently assembled about it.

## Three questions with different answers

**Do higher-volume hospitals tend to have better survival?** Table 4 gives favourable results in 11 of 13 adjusted studies. The two exceptions were England and the Netherlands. Table 2 adds up to 1,517,848 study entries. A Gemini screen proposed double counting. The sum checks out, but overlapping calendar years and generic database names cannot establish duplicated patients. For example, [study 15](https://pubmed.ncbi.nlm.nih.gov/28594743/) describes a nationwide administrative database. We have no person linkage. Keep the overlap question open.

**Where should a hospital lose designation?** The [Dutch study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8071237/) included 11,917 adults across 13 centres. Its descriptive split was 180. Its adjusted odds ratio for in-hospital death per 50 extra patients was 0.97 (95% CI 0.90–1.04). A volume slope cannot price the consequences of rerouting patients, changing staffing or closing a site. The review explicitly leaves the optimum unresolved. A minimum could serve other objectives such as maintaining team competence.

**Could the site classifications tell us which rule was used?** We applied the line to the published counts. These are calculated pass/fail labels, not observed accreditation decisions. Every integer in each interval gives exactly the same classifications as 240.

| Registry figure | Sites below 240 | Equivalent annual cutoffs | Number |
|---|---:|---:|---:|
| [2023, Fig 24](https://www.acutezorgeuregio.nl/wp-custom/uploads/241107-Rapport-Landelijke-Traumaregistratie-2023-def.pdf#page=23) | 4/13 | 225–268 | 44 |
| [2024, Fig 25](https://www.lnaz.nl/cms/files/documenten/rapport_landelijke_traumaregistratie_2024_-_web.pdf#page=23) | 1/11 | 216–270 | 55 |
| Both years | 5/24 site-years | 225–268 | 44 |
| Adding [2022, Fig 22](https://netwerkacutezorgnhfl.nl/wp-content/uploads/2024/05/Rapport-Landelijke-Traumaregistratie-2018-2022-definitief-1.pdf#page=65) | 9/37 site-years | 226–245 | 20 |

The earlier year supplies a real test of the 44 rules. A site with 225 separates 225 from 240. Sites with 245 and 260 separate 268 from 240. In total 24 rules disagree with 240 somewhere in 2022, by at most two sites each. This retrospective check uses historical volumes as fixed inputs. It cannot capture how hospitals would adapt to new rules. Site rosters changed, including a midyear consolidation in 2023. These counts cannot measure improvement over time.

The reporting unit matters too. In 2023 LUMC and HMC Westeinde recorded 210 and 224. Neither clears 240. Summing the two locations clears it, even before including the third partner that year. A network total answers a different question about where experience accumulates. Registrations can also include transfers.

[Lean](Volume.lean) proves the exact interval for any observed set straddling the cutoff. Its endpoints are one above the largest failing volume and the smallest passing volume. [Source replay](volume.py) checks PDF hashes, extracts the chart labels and reads the review tables. This is an identification result for a classification rule. Even a unique recovered rule would leave the clinical optimum unknown.

[Earlier quantitative review and decision history](volume_pool.md) · Reconstruction of the adjusted mortality estimate and the contrast behind it.
