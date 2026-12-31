# Could herds stay on the exposed Agulhas Plain year-round?

[Which part of a coastal community would we find?](SHELFAREA.md)

> **Working note · open for review.** AI-assisted reanalysis of open fossil measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Agulhas%20grazer%20movement).

At Pinnacle Point 30 a hyena den preserved herbivore teeth about 151,000 years ago. The [isotope study](https://doi.org/10.1016/j.quascirev.2020.106221) places the sea about **91 km from the den**. Land now under water held grazing animals and predators. A coastal location on today's map could be a long walk inland when the teeth accumulated.

I would keep herds feeding locally through the year as a plausible reconstruction. The [strontium study](https://www.sciencedirect.com/science/article/pii/S0277379116301056) places most grazing on the plain, with limited use of the higher ground to the north. East–west travel within the plain remains a different question. In a new comparison of third molars, other grazers varied more in carbon than the presumed local reedbuck. Oxygen showed no corresponding increase. A simulated round trip can fit both signals under some assumptions, including in the reference animals.

## Why this matters for people

A family could follow a productive shoreline while keeping ties to hunters based on the plain. If herds stayed within reach, children learning tides and adults tracking game might draw on the same food network. If herds moved seasonally, the same community might rely on visiting hunting parties or exchange with other groups. Neither arrangement requires the interior to have been a refuge for people excluded from a better coast.

The den predates the [Klasies and Pinnacle Point shell harvests](SEASONS.md). It documents a possible landscape configuration. It cannot place a human household or a herd beside those later shell collectors. Flooding can remove grazing ranges, freshwater sources and meeting places as well as shoreline settlements. That loss affects the inland comparison too.

## A comparison using the same tooth position

I used [Hodgkins and colleagues, Mendeley Data V2](https://doi.org/10.17632/sbccnr2d6p.2), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The workbook contains 300 measured rows. All 137 third-molar measurements match their sample labels after removing spaces. There are 21 third molars, of which 17 have at least four measurements. Each retained tooth receives equal weight. The comparison pools several other genera and retains one uncertain identification, so it addresses a different question from individual genus tests.

| Mean across teeth | Reedbuck (6) | Other grazers (11) |
|---|---:|---:|
| Mean carbon δ¹³C (‰) | −9.358 | −9.497 |
| Mean oxygen δ¹⁸O (‰) | −0.620 | −0.689 |
| Carbon range over four positions (‰) | 0.766 | 1.315 |
| Oxygen range over four positions (‰) | 2.129 | 1.921 |
| Distance spanned by four positions (mm) | 11.227 | 13.415 |

For each tooth I averaged over every subset of four measurements. A second calculation counts how often each sorted value supplies the maximum or minimum. The script checks agreement. For five observations the [Lean proof](Grazers.lean) bounds the average four-point range between 80% and 100% of the full range.

The mean carbon range difference was **+0.548‰** before rounding the group means. Relabelling the six reference teeth in all 12,376 ways gave a two-sided fraction of 0.057. Resampling teeth within groups gave a 95% percentile interval of +0.153 to +0.959‰. With only six reference teeth the bootstrap samples a narrow empirical distribution. The permutation assumes exchangeability across taxa. I would treat this difference as exploratory. The oxygen difference was −0.209‰ with an interval of −1.114 to +0.638‰.

* Using four consecutive positions brought mean spans close together at 7.58 and 7.37 mm. The carbon difference remained +0.480‰. For all pairs separated by 5 to under 8 mm, mean absolute carbon changes were 0.423 and 0.824‰ and oxygen changes were 1.071 and 1.096‰. Equal millimetres need not represent equal time.
* Removing each other taxonomic label in turn left a carbon difference between +0.422 and +0.633‰. Restricting the full sampled span to 6–20 mm left twelve teeth and reversed the small oxygen difference.
* Carbon and oxygen had positive within-tooth Pearson correlations in 9 of 11 other teeth and 2 of 6 reedbuck teeth. For successive changes those counts became 6 and 4. A shared trend across the crown can coexist with weak agreement between neighbouring changes.

## How easily could a trip hide?

For each tooth I compared staying in one zone with visiting another for any one interior block of measurements and returning. The trip can run in either direction. For each adjacent pair I subtracted the change predicted by zone membership from the measured change in each isotope. The score is the largest absolute residual across both channels and all pairs. The best trip minimizes that score. It has more freedom to fit noise, especially on longer teeth.

Consider an illustrative zone difference of 3‰ in carbon and 1‰ in oxygen. These are scenario values with no calibration to kilometres.

| Teeth | Median residual if staying | Abrupt trip | Smoothed trip |
|---|---:|---:|---:|
| Reedbuck | 1.241‰ | 2.797‰ | 1.269‰ |
| Other | 1.432‰ | 2.455‰ | 1.369‰ |

The abrupt trip needed larger residuals than staying for every tooth. Smoothing the zone signal with weights ¼, ½, ¼ across neighbouring positions improved the trip score over staying in 8 of 11 other teeth **and 4 of 6 reedbuck**. At a 1‰ contrast in both channels the smoothed trip improved the score in all six reference teeth. Improvement alone would identify journeys even in the animals chosen to represent local foraging. Their actual movements remain unknown.

Smoothing assumes the starting zone outside the sampled series and equal spacing in sample order. It illustrates signal averaging during tooth formation without estimating its duration. Real local diets, drinking sources, maturation and measurement error can all contribute residual changes. The model weights both channels equally in per mille. A journey outside the recorded interval or between isotopically similar zones could leave little trace. With unrestricted local variation either history can match any pair of changes. Independent local bounds and evidence for the contrast between zones would make the comparison more informative.

## Reproduction

[Tooth analysis](grazers.py) and [output](grazers.txt) include the sensitivity checks and 20,000 bootstrap draws. [Journey analysis](journeys.py) and [output](journeys.txt) include nine zone contrasts, both recording assumptions and a separate illustrative residual cap of 1‰. The scripts fetch the archive in memory and verify the workbook digest. The proof checks the five-point arithmetic and conditional bounds on two isotope changes.

```sh
for f in grazers journeys; do
  uv run --python 3.13 --with numpy==2.6.0 --with openpyxl==3.1.5 python "$f.py" > "$f.tmp" && diff -u "$f.txt" "$f.tmp" || exit 1
done
lean +leanprover/lean4:v4.36.0 Grazers.lean
```
