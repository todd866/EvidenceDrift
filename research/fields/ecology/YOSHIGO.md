# Did children at the shell mound grow up eating alike?

[Who could join a coastal community?](JOMON.md)

> **Working reconstruction · open for review.** AI-assisted comparison of two published Yoshigo tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Yoshigo%20diet). Only aggregate calculations are shared here.

Imagine two children growing up near the same bay. One family has regular claims on fish landed by relatives. The other supplies plant foods and gets a smaller share of the fish. Years later both children could have become skilled fishers while the difference between their diets persisted. Another possibility is that people from several places arrived at the bay with different food traditions.

**At Yoshigo, differences between people in childhood still show up in a second tissue after allowing for two proposed childhood origins.** That gives reasons to look for enduring differences within a coastal community. The measurements cannot distinguish family entitlements, food preferences, different neighbourhoods or occupations centuries apart.

## Whose teeth?

At the Yoshigo shell mound on the northern coast of Japan's Atsumi Peninsula, excavators recovered remains of about 300 people in 1922. The studies place the burials roughly 3,200–2,800 years ago. [The strontium study, Appendix 2](https://hdl.handle.net/2433/85227) selected 39 people for a study of ritual tooth removal. I matched the collection numbers of all 38 Yoshigo entries in [the carbon study, Table 1](https://doi.org/10.1002/ajpa.22775) to that appendix. Reported sex and age class agreed for all 38. Both studies used third molars, which record roughly ages 9–13 in their interpretation. The match is by person. It does not require the same tooth surface.

Enamel carbon reflects the mix of foods during tooth formation. Bone collagen gives more weight to dietary protein and can record later years. People might obtain much of their protein from fish while getting most of their energy from plants. The two measurements cannot be subtracted to estimate a change in seafood consumption.

The first study treated enamel strontium ratios above 0.7092 as evidence of growing up elsewhere. Marine food itself supplies strontium near that ratio. Some local plants also exceeded the threshold. Food can travel between people, so I use this division as a rough comparison and keep the question of movement open.

## What changes when the same people are compared?

| Measurement | Above threshold | Within proposed local range | Difference ± descriptive SE |
|---|---:|---:|---:|
| Enamel δ¹³C, all 38 | −11.34 | −10.85 | −0.49 ± 0.42 |
| Enamel δ¹³C, paired 25 | −11.65 | −10.91 | −0.75 ± 0.49 |
| Collagen δ¹³C, paired 25 | −16.83 | −15.98 | −0.85 ± 0.75 |
| Collagen δ¹⁵N, paired 25 | 10.28 | 11.23 | −0.95 ± 0.89 |

Values are per mil. Only 11 of 14 above the threshold and 14 of 24 within range have both collagen readings in the table. Restricting the sample makes the enamel difference larger. The standard errors assume independent people and omit uncertainty about the baselines and selection. I would put little weight on the exact group differences.

A stronger pattern emerges when asking whether people with higher enamel carbon also tended to have higher collagen values. I subtracted each strontium group's own mean from each measurement and correlated the remaining differences.

| Comparison | Enamel carbon with collagen carbon | Enamel carbon with collagen nitrogen |
|---|---:|---:|
| All 25, original readings | 0.624 | 0.638 |
| After removing group means | 0.595 | 0.613 |
| Adults only, removing group means again (21) | 0.589 | 0.590 |
| Removing separate means by sex and strontium group (25) | 0.621 | 0.647 |

The group split accounts for about 12% of the total centred carbon cross-product, the sum of each person's two deviations multiplied together. That is a description of this sample, not the share of diet explained by migration. The carbon correlation after centring stayed between 0.504 and 0.673 when I removed each person in turn. Moving the threshold across five choices from 0.7091 to 0.7095 gave 0.556–0.614. These checks reuse the same small sample.

## A difference can persist while everyone changes

The carbon paper argues for broad dietary continuity across life. Its interpretation of marine protein alongside terrestrial energy is plausible. The correlation has a specific limitation. Imagine adding the same 3‰ to every later carbon measurement. The correlation would stay exactly the same. Comparing people who died at different ages also cannot recover a shared change in everyone's diet. Age windows overlap for younger individuals, and even in adults the two tissues emphasise different parts of a meal.

I would keep a history in which children and adults performed different jobs, yet family differences persisted through [claims on a catch](CREWS.md) or [access to other households](HOSTS.md). A rival explanation is that changing food webs or differences among generations shifted both measurements together. The cemetery spans too much time to assume everyone ate together. Establishing residence would require better local food baselines and chronology.

For an earlier coast the lesson concerns who is represented. A child could eat fish supplied by others, learn a route later and spend adulthood ashore. Marine food does not assign a person time in the water, a swimming advantage, exposure to fighting or a particular facial shape. [Skateholm](LAGOON.md) and [the changing Cape shoreline](SHELFAREA.md) pose different versions of the same sampling question. Yoshigo supplies no direct evidence of those populations' institutions.

## Reproduce

Run `sh replay_yoshigo.sh` here with Python 3 and Lean 4.36.0 via elan. The [aggregate code](yoshigo.py) uses sums in tenths of a per mil to generate the [main results](yoshigo.txt). [Tests](test_yoshigo.py) check the decomposition and a common shift. [Lean](Yoshigo.lean) checks the conditional carbon arithmetic only.

For the optional [source check](check_yoshigo.py), set `YOSHIGO_DATA` to a directory with the [2009 repository PDF](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/da9d561a-88ef-444e-9bfe-3ebffc04c7c6/content) as `yosh.pdf` and the [2015 PDF version used](https://anthropogoniques.com/wp-content/uploads/2019/01/42d5f-kusakaetal2015.pdf) as `jom.pdf`. The same command uses uv to verify the file hashes, reconstruct the aggregate sums and compare [additional checks](yoshigo_checks.txt). There the threshold is multiplied by one million. The last two lines give omission ranges for carbon and nitrogen respectively. Neither the papers nor person-level records are included.
