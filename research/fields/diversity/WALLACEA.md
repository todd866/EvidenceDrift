# How much of the first voyage can present-day DNA recover?

> **Working note · open for review.** AI-assisted reanalysis of aggregate genetic model fits. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wallacea%20ancestry%20models). No individual records or sequence analysis.

[Inter-island movement of obsidian and evidence for recurring contact](../ecology/OBSIDIAN.md)

A community can establish a crossing, pass on knowledge of currents and landing places, and leave few descendants in the next population sampled there. In Wallacea, the islands between the Asian and Australian continental shelves, later traffic from New Guinea could also leave a genetic trail pointing back along a much older route. Both processes make a modern ancestry map hard to read as a map of the [first crossings to Sahul](LANDFALL.md).

**Of 14 sampled populations, 13 have at least one published fit using a proxy for early ancestry. Only five use such a proxy in every listed fit.** The eight in between matter. A model can accommodate an early connection without resolving whether the signal comes through a separate local lineage.

## What changes with the reference population?

The [Wallacea study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11670103/) used qpAdm to compare genetic mixtures. I used the 45 retained Wallacean fits in [Dataset S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd02.xlsx), excluding the Borneo and West Papua comparisons. Each fit describes a target sample using genetic similarities to reference samples. A fit passing the screen means the test did not rule it out. Its P value is not a probability that the migration happened.

One early reference is a [roughly 7,200-year-old forager from Sulawesi](https://www.nature.com/articles/s41586-021-03823-6). The other is a present-day Onge reference from the Andaman Islands. Neither directly samples the first people to cross Wallacea tens of thousands of years earlier.

Holding the other two sources at Sorong and Indigenous Taiwanese, the ancient reference appears in nine targets and the Onge reference in eight. Six allow both, making eleven distinct targets. In those six paired comparisons, switching from Onge to the ancient reference changes the early coefficient by less than 0.8 percentage points in either direction. Yet the Sorong coefficient falls in all six by 1.11–2.95 points and the Taiwanese coefficient rises in all six by 1.23–2.86 points. The fits share data and references. The workbook supplies no covariance for these paired changes.

## Which alternatives survive?

| Rule applied to the published rows | Fits | Targets left | Early reference in any fit | In every fit |
|---|---:|---:|---:|---:|
| All listed | 45 | 14 | 13 | 5 |
| Fewest sources per target, keep ties | 34 | 14 | 12 | 7 |
| P above 0.05 | 27 | 10 | 10 | 3 |
| Every coefficient at least 2.576 standard errors above zero | 35 | 13 | 12 | 6 |

The final two screens are my sensitivity checks. They discard entire targets. A target with no remaining fit has an unknown contribution under that screen. I recalculated the chi-square tail probabilities from the workbook. The [supplementary methods](https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sapp.pdf#page=2) describe a much larger search. This exercise cannot recover unlisted alternatives or correct for model selection.

## How much could be hidden inside another source?

The study's separate ancestry graph places about a fifth of the Sorong reference on a deep branch. The paper favours a New Guinea origin for it. To give a local-continuity account more room, suppose a fraction q of each Sorong coefficient belonged on the early Wallacean side instead. This deliberately combines two different models as a sensitivity exercise. The graph does not establish a local fraction of 20%.

Let F sum the two early proxy coefficients, M sum Baining, eastern Papuan highlands, Keerom and Sorong, and S denote Sorong alone. Leave Thai and Taiwanese coefficients aside. The difference between the two sides is F − M + 2qS. Select one listed fit per target and average the differences giving each target equal weight.

| Fraction reassigned | Smallest mean difference | Largest mean difference |
|---|---:|---:|
| None | −33.69 points | −25.54 points |
| 20% | −25.79 | −13.36 |
| 50% | −15.61 | +6.04 |

Across 756,000 combinations, the first possible reversal comes at **40.7%**. To reverse every combination takes about 97.3%. The latter is an extreme mathematical scenario. The calculation permits a different reference set in each target, even where a single joint history might prohibit that combination.

A different summary asks how often the remaining M share reaches three quarters of F + M within each target. With no reassignment it does so in every fit for eight targets and in at least one fit for ten. With 20% reassignment the counts are two and ten. This fraction describes reference weights. The study's historical migration estimates also depend on genealogy and timing. Kinship to a reference population does not by itself date a crossing or reveal its direction.

I would keep substantial later movement in the reconstruction. A large early seafaring community followed by replacement and a small early community followed by growth elsewhere can both leave a weak local signal. These data cannot choose a northern or southern sailing route, or tell us how coastal the founders were before reaching the islands.

## Replay

[Code](wallacea.py) pins the workbook digest and uses per-target extrema. [Output](wallacea.txt) includes the threshold checks. A [second calculation](test_wallacea.py) uses the source labels, rounds coefficients to billionths and enumerates every combination. [Lean](Wallacea.lean) checks the reallocation identity and sum bound on a common integer scale. Neither check validates the historical labels. From this directory run

```sh
uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.6.0 --with scipy==1.18.1 python wallacea.py > /tmp/wallacea.out
diff -u wallacea.txt /tmp/wallacea.out
uv run --python 3.13 --with openpyxl==3.1.5 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_wallacea
lean +leanprover/lean4:v4.36.0 Wallacea.lean
```
