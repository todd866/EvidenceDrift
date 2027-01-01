# What did the swimmers do on land?

> **Working analysis · open for review.** AI-assisted reconstruction of published aggregate estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Swimming%20and%20growth). The original time coding and model covariance would help refine the estimates.

A child can train in the water and spend more time running and jumping than a neighbour who rarely swims. A fishing settlement could organise work the same way. Some children might practise diving and carry gear uphill. Others might work from boats and spend little time carrying loads. Recruitment, terrain and division of labour can change what growing bones experience together.

**In two modern cohorts the skeletal findings depended on the part of the body and on whether we compared starting levels or subsequent growth. Both studies excluded the head from their whole-body outcome.** Neither tells us how a change at the hip or leg tracks a change at the brow.

## The swimmers also reported more impact activity

The [Memphis study, Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5764834/) followed 128 non-elite swimmers and 106 controls aged 8–18. The swimmers averaged a year younger, weighed 7.5 kg less and reported more calcium intake. The analysis excluded 87 participants from minority groups because few were swimmers, and ten more for inconsistent swimming reports. These comparisons concern a selected cohort.

Reported high-impact activity averaged 4.5 hours a week among 116 swimmers and 2.4 among 80 controls. **How extreme would the missing reports have to be to erase that difference?** Give all 12 missing swimmers zero hours. The 26 missing controls would still have to average 9.24 hours per week to equalise the full-group means. Allowing the printed means to round in the direction most favourable to equality lowers the threshold to 8.90. This addresses missing reports alone. It cannot correct recall errors, differences in force per landing or how the original sample was selected.

## Starting level and rate of change

Table 2 gives adjusted baseline bone mineral content excluding the skull of 1,201 g for swimmers and 1,152 g for controls, a 49 g difference among 195 people. In 35 matched pairs selected for reduced high-impact activity and a stronger swimming contrast the adjusted difference was 144.6 g. The text gives p = 0.001 for this comparison and the table gives 0.011. Both favour swimmers. Selection into that subset changed the question as well as the estimate.

Table 3 asks about growth. With swimmers coded 1 and controls 0, the printed time coefficient applies to controls. Add the group-by-time coefficient for swimmers. I use the paper's annual interpretation of time. These are conditional slopes holding the other predictors fixed. Real children also grow heavier and advance through puberty.

| Mineral content | Controls, g/year | Swimmers, g/year | Swimmer minus control change over two years | Approximate 95% interval |
|---|---:|---:|---:|---:|
| Body excluding skull | 33.5 | 20.3 | −26.4 g | −68.0 to +15.2 g |
| Hip | 0.7 | 0.4 | −0.6 g | −1.78 to +0.58 g |

The intervals double the printed interaction estimate and its standard error and use a normal approximation. The paper finds no statistically significant difference in either slope. The body interval still allows materially slower growth among swimmers. To claim equivalence with a symmetric margin using a 90% interval, that margin would have to exceed about 61 g over two years. No biological margin was specified here.

The fitted weight term is 23 g of body mineral per kilogram. As a sensitivity calculation, 1.15 kg more weight gain among swimmers would offset the −26.4 g time contrast with the other model terms fixed. This is arithmetic within the model. The observed difference in weight gain is unknown here. The authors report 155 of 234 provided all three assessments. Younger participants and controls were more likely to miss follow-up. The adjusted baseline comparison and repeated-measures model use different analyses, so adding their two contrasts would not reconstruct an observed final difference.

## Which part of the skeleton changed?

An [eight-month study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5819466/) separated 23 swimmers who only swam, 11 who also reported over three hours of other sport a week, and 28 controls. Five of the eleven lifted weights and six played higher-impact sports. Subtracting the adjusted means before training from those after gives changes in **areal mineral density** in mg/cm². These units cannot be added to grams of mineral from Memphis.

| Region | Swim only | Swim plus sport | Controls | Extra sport minus swim only |
|---|---:|---:|---:|---:|
| Hip, trochanter | 14 | 36 | 4 | +22 |
| Hip, femoral neck | 19 | 19 | 11 | 0 |
| Lumbar spine | 35 | 30 | 25 | −5 |
| Body excluding head | 23 | 22 | 16 | −1 |
| Arms | 18 | 14 | 12 | −4 |
| Legs | 32 | 18 | 36 | −14 |

Only the trochanter showed a reported overall group-by-time interaction among these six outcomes. The pairwise comparison of the two swimming groups there was reported at p = 0.05. The apparent leg difference points the other way but lacks that statistical support. Rounding each mean to the nearest 1 mg/cm² allows up to 2 mg/cm² error in a four-mean contrast. The subtotal difference can disappear from rounding alone. The table cannot supply the covariance needed to reconstruct paired uncertainty.

## Implication for a coastal history

I put more weight on the [randomised jumping comparison](JUMPS.md) for what extra land loading can do to swimmers' legs. The observational cohorts show why we cannot assign its effect to everyone who swims. Even among [working divers on Jeju](DIVERHIP.md), farming was common. A maritime community with heavy shore work could maintain substantial loading while passing diving skills through a small number of families.

The [local wall calculation](WALLBUDGET.md) puts one hypothetical saving near 0.13 grams of tissue. Neither body mineral content nor areal density measures that same quantity. For a history linking lighter skeletons to brow reduction, the missing observation is joint variation in cranial geometry, limb structure, body size and workload in the same people over time. Even that would leave developmental responses and inherited selection to separate.

Run `sh replay_swimchange.sh` here with Python 3.9+, curl and Lean 4.36.0. The [replay](replay_swimchange.sh) verifies two article digests, runs the [extraction](swimchange.py), compares [output](swimchange.txt), runs [tests](test_swimchange.py) and checks [Lean](SwimChange.lean). Lean verifies activity and rounding bounds and interval arithmetic given the inputs. No individual records or regression refits were used.
