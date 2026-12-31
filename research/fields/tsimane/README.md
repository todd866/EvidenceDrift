# Who contributes evidence about change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Ftsimane%2FREADME.md). Please use public evidence only.

[What can these answers mean?](MEANING.md) Start with the alternative histories before reading the score comparisons.

The [study](https://doi.org/10.7554/eLife.59437) describes a cross-sectional analysis. This exploratory [audit](panel.py) of the [replication data](https://doi.org/10.5281/zenodo.4567498) asks what longitudinal inference the archive can support. Only aggregates are retained.

670 complete observations cover 528 people. 128 have repeated records, 125 distinct ages, 27 different wealth rounds and two different communities. Only 25 nonmovers span wealth rounds. Village inequality pooled over rounds offers no within-village time contrast. Reconstructing it by round produces unstable slopes under village omission.

Across 339 people with joint symptom and conflict observations the first-record correlation is +0.253. Among the 45 with paired observations it starts at −0.240. The change correlation is −0.107. Recorded conflict falls in 36 and stays level in nine. No pair supplies the rising contrast. Check wave coding, interview comparability and follow-up selection before interpreting direction. The change in sign already appears when restricting the first available records to people with two observations.

OLS sensitivity fits on standardized depression scores are separate from the published Bayesian analysis. Leave-village-out ranges measure influence, not uncertainty intervals. Neither a causal effect nor an error in the authors' analysis follows.

## Can a pooled association arise entirely from a shared shift between visits?

Yes, in this selected subset. [The paired audit](conflict.py) uses the raw scores. It checks agreement of age and wealth-date offset ordering, identical selected fields at tied ages, and complete paired data. All 45 pairs have the same village and household wealth value across visits and both records link to wealth round 3. First and last mean earlier and later observed ages for each person. They need not be common calendar waves.

| Raw measure | Earlier mean | Later mean | Down / equal / up |
|---|---:|---:|---:|
| Conflict count | 2.244 | 1.311 | 36 / 9 / 0 |
| Depression score | 48.711 | 40.200 | 41 / 0 / 4 |
| Other problems | 3.711 | 3.867 | 17 / 11 / 17 |

Pearson r for conflict and symptoms is +0.3574 across 90 records, −0.2398 earlier, +0.1140 later and −0.1066 across 45 changes. Even singles in the same eight villages (124 people) yield +0.3104. Restricting geography alone does not recreate the reversal.

For equal occasion sizes n the pooled sum of centered products equals the two separately centered sums plus n/2 times the product of the two mean differences. For conflicts the within-occasion term is −20.622 and the between-occasion term +178.733, giving +158.111 overall. For other problems from the same interview, the respective terms are +139.444 and −29.789. A uniform decline across problem categories would not describe these records.

Those reporting fewer conflict categories had a mean symptom score decline of 8.583 points (33/36 scored lower). Those unchanged averaged 8.222 (8/9 scored lower). The signed change contrast of −0.361 ranges from −1.071 to +0.628 omitting one village at a time. Nine unchanged people give little precision. This is not evidence of equivalence.

The [methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8225390/) describe summed affirmative answers by partner type. Fewer categories need not mean less severe conflict or safer relationships. The archive cannot distinguish resolution from withdrawal or changed elicitation. Establishing that distinction would require opportunities for contact, partner-specific responses, wording and interviewer continuity, dates and reasons for reinterview. The aggregates do not establish which mechanism operated. This is an exploratory contrast, separate from the paper's wealth models. No treatment effect is estimated.
