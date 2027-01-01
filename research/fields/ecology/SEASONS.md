# Did people stay on the South African coast all year?

[Who did the work after the tide turned?](LIDS.md)
[A trip-level comparison](SHORESEASON.md) checks which shifts survive allowing multiple specimens from one harvest.

[A known-month check](SHELLCLOCK.md) revisits how securely the winter labels identify winter collecting.


> **Working note · open for review.** AI-assisted reanalysis of an accepted manuscript. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20harvest%20seasons). We checked two archival formats of the same study. The final typeset tables and individual shell supplement remain unverified.

[How quickly did the shell-rich layers build up at Ysterfontein?](YSTER.md)

[Stone procurement as the Pinnacle Point shore moved](COBBLES.md)

[Inland springs and technical activity around 105,000 years ago](SPRINGS.md)

[Shell density and cave use as the Blombos shoreline moved](BLOMBOS.md)

**At Klasies River, each of three sampled layers contains evidence for shell collection in all four seasons.** At Pinnacle Point 5–6, a later sequence shows a substantial shift from autumn towards winter collection. Both findings fit a coast that people knew and used across seasons. Neither tells us how long the same households stayed.

[Herd movements on the exposed Agulhas Plain](GRAZERS.md)

The [study](https://doi.org/10.1016/j.jhevol.2018.12.009) uses oxygen isotopes near the last growth edge of marine snail opercula to infer when the animal died. Interpreting that as a harvest date assumes collection of live animals. From harvest to residence there are further steps. Someone could take food back to camp, a crew could supply other households, or several visitors could leave remains in the same layer. Shell survival and collection by excavators also enter the record.

## The interval around 100,000 years ago

These are the manuscript's approximate context ages. None of the three intervals directly samples the year 100,000 years ago. A layer's age range need not equal its duration.

| Klasies context | Thousand years ago | Spring | Summer | Autumn | Winter |
|---|---:|---:|---:|---:|---:|
| MSA I | 115–120 | 1 | 3 | 1 | 1 |
| MSA II lower | 90–95 | 3 | 3 | 4 | 2 |
| MSA II upper | 80–85 | 8 | 1 | 2 | 1 |

If assignments are accurate, a fixed rule that everyone collected this species only in summer across all three contexts fits poorly. A mobile group that changes its schedule remains plausible. In the oldest layer, one year with six shells spread over four seasons gives the same totals as four separate years each contributing shells in one season. Even four harvests in one year would leave room for absences between trips. The [formal example](Seasons.lean) checks that the two calendars agree when pooled.

A durable coastal community could rotate its collecting parties. Alternatively, groups with inland bases could return at different times under shared access arrangements. These histories differ in who teaches children, who can deny access to a landing and who settles disputes. A surviving cave could record both systems while a residential site nearer the old shoreline disappears. I would look for short occupation surfaces linking several foods with independent seasonal markers and evidence of local production and repair. Continued use of the cave and continued residence elsewhere on the coast are separate questions.

## A change in the harvest calendar at Pinnacle Point

Following the manuscript's Figure 6 comparison, I combined LBSR and ALBS as earlier and SADBS and OBS1 as later. These deposits cover parts of roughly 89–66 thousand years ago. The single DBCS shell falls outside this comparison. The manuscript reconstructs a retreating shoreline around the transition. A longer trip could change which catches reached the cave even if a settlement followed the coast.

* Table 3 gives the earlier group 8 autumn shells out of 11 and no winter shells. The later group has 3 autumn and 9 winter out of 22.
* Table 2 instead implies 13 earlier and 20 later. It places 7 shells in ALBS and 15 in SADBS, compared with 5 and 17 in Table 3.
* As a sensitivity check, move two SADBS shells into ALBS without changing their seasonal assignments. Across all ten possible allocations, the earlier autumn share exceeds the later one by **46.5–71.9 percentage points**. The later winter share exceeds the earlier one by **19.6–45.0 points**. These bounds assume only layer membership changes. Recomputing isotopic corrections by layer could also change a season.

The four-season exact comparison gives p = 0.0031 for the printed layer rows and ranges from 0.000053 to 0.0634 after the two-shell transfer. The manuscript describes the shift as statistically uncertain. Shells from the same gathering trip need not be independent, so the arithmetic alone cannot resolve sampling uncertainty.

## Why the comparison between sites needs clarification

[Archived PDF, Tables 2–3](https://nora.nerc.ac.uk/id/eprint/522049/1/Loftus_etal_postreview.pdf) and [Cambridge manuscript](https://www.repository.cam.ac.uk/handle/1810/288504) carry the same counts. These versions share a source. The half-year and quarterly classifications are separate procedures. The manuscript allows an unassigned boundary case, which can explain 33 half-year assignments for 34 shells.

| Reading of Table 3 | Pinnacle Point cool / warm | Klasies cool / warm | Two-sided exact p |
|---|---:|---:|---:|
| Site rows | 22 / 11 | 11 / 19 | 0.0237 |
| Sum of layers | 11 / 22 | 11 / 19 | 0.7978 |

Reversing the Pinnacle Point layer columns would reconcile those totals. The site rows agree with the manuscript's narrative and the pooled half-year counts. I would give that reading more weight pending the shell records. The quarterly site counts agree with the layers, but the pooled autumn entry is 19 where the two sites give 18. The quarterly site comparison gives exact p = 0.359 and Williams-adjusted likelihood-ratio p = 0.355. I could not reproduce the manuscript's p = 0.03 using these site counts. The two sites also sample different time ranges. A geographic contrast would mix location with time even after resolving the table.

## Reproduce

The [script](seasons.py) checks both document hashes and the relevant rows in memory. It enumerates fixed-margin two-row tables, summing probabilities no greater than the observed table's probability. It also reports uncorrected Pearson tests, Cramér's V and Williams-adjusted likelihood-ratio tests in the [output](seasons.txt). These exploratory tests assume exchangeable shells under the null. The Lean file checks the integer bounds after transfer with common denominator 260 and the calendar example. Neither calculation validates the season assignments.

```sh
uv run --python 3.13 --with pymupdf==1.28.2 --with scipy==1.18.1 --with numpy==2.6.0 python seasons.py > seasons.tmp
diff -u seasons.txt seasons.tmp
lean +leanprover/lean4:v4.36.0 Seasons.lean
```
