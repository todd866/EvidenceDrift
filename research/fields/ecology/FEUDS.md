# Did raiding communities also report duels at home?

> **Working note · open for review.** AI-assisted historical comparison. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Duels%20and%20raids). The records describe practices reported for historical survey units. They do not measure approval, present behaviour or individual traits.

[Can political authority be ordered on a single scale?](COUNCILS.md)

[Central California burial evidence for sharp and blunt injuries](../face/CALTRAUMA.md)

**At least 13 of 34 Northwest Coast records combine duels within the community with frequent offensive raids. At most 14 of 55 California records can do so.** Even giving every missing entry the value most favourable to reversing that comparison, the shares differ by at least 12.8 percentage points. The connection to fishing rights is much harder to establish.

## Why the definition of warfare matters

The [survey definitions](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/variables.csv) reserve warfare for organized factions capable of sustaining a series of battles. Raids can be short operations by small parties. All 34 northern records and 54 of 55 California records explicitly code warfare as absent. Among those 88, at least 34 report launching or receiving more than four raids a year in at least one direction. Across the entire collection, the corresponding minimum is 65 of 168 records coded without warfare.

| Historical survey region | Duels reported | Frequent offensive raids | Frequent incoming raids | Both duels and frequent offensive raids, allowing missing codes |
|---|---:|---:|---:|---:|
| Northwest Coast | 13/19 | 19/32 | 22/32 | 13–19 of 34 |
| California | 2/14 | 6/44 | 9/44 | 0–14 of 55 |

The first three columns use known responses for each question. The last uses all records. A known negative on either question rules out the combination even when the other answer is missing. Both practices occurred within the same survey unit. They need not have involved the same households, participants or years.

Giving each distinct language identifier equal weight within a region leaves a minimum northern share of 36.36% against a California maximum of 31.30%. Moving the five California records numbered 35–39 into the northern group gives 13/39 against at most 14/50. Moving 30–34 the other way gives 13/29 against at most 17/60. These checks do not resolve shared sources, ancestry, regional contact or historical disruption. With the original regions the [integer bound](Feuds.lean) also survives four additional changes of joint status. Five adverse changes can overturn it.

## Does raiding predict duelling within the north?

That is a different question. Among the 19 northern records with both answers, 13 of 15 frequent raiders and zero of four others report duels. All 13 positive records describe duels as rare or absent **between kin**. The distinction between kin and other neighbours could matter more than a single rule for the entire settlement.

Fifteen duel codes and two raid codes are missing. Across all 131,072 binary completions the difference in duel prevalence between frequent and other raiders runs from −7.3 to +90.5 percentage points. Only 20 assignments give a zero or negative difference. This count carries no probability interpretation. Reports about several neighbouring communities may share the same omission.

To erase the positive direction, every missing duel status among those ultimately classed as less frequent raiders must become positive, and at most one more frequent raider can have duels. That requirement follows from four known negative duel codes in the lower group, at least thirteen positive in the upper group and 19–21 frequent raiders. Changing the outcome to incoming raids widens the range on the negative side to −25.0 points. Treating moderate offensive raiding as high moves it to −35.2.

## Can ownership explain the difference?

[Work on aquatic resources and hierarchy](https://doi.org/10.1073/pnas.2016134118) and the [debate over political differentiation](https://doi.org/10.1111/1467-9655.70202) motivate a narrower question. Could rights over productive sites reduce local duels while encouraging raids against outsiders?

All 34 northern cases record fishing-site ownership, so the region offers no local comparison with its absence. Across the two regions there are 61 records with ownership, 27 in the absent or nonprivate category and one unknown. Only **two of the 27** have a duel code. The comparison category combines lack of fishing sites with sites held under other arrangements.

I matched records without reuse within region and fish supply category. The 15 possible pairs all come from California. Averaging over uniform selection from each larger side gives the following differences in percentage points, allowing missing outcomes to take either value.

| Outcome | Lower | Upper |
|---|---:|---:|
| Duels | −90.6 | +56.1 |
| Frequent offensive raids | −6.1 | +31.1 |
| Frequent incoming raids | +1.1 | +38.3 |
| Raids to avenge poaching | −12.8 | +11.7 |
| Frequent offensive raids without duels | −11.7 | +31.1 |

The incoming contrast can reverse when the choice of pairs also varies. Its possible excess among owners ranges from −4 to +10 records. Restricting to jointly observed duels and offensive raids leaves only two pairs. The poaching question covers resources generally. It cannot identify attacks over fishing grounds.

For a vanished coastal settlement, I would allow a host to mediate between relatives, tolerate formal challenges between unrelated neighbours and organize defence against visitors. The same landing could instead support reciprocal access and less retaliation. The historical records show that internal contests and organized raids can coexist. They leave the weapon, frequency of blows, distribution of injuries and selection on the face unresolved. A [comparison of local dispute settlement](../face/DISPUTES.md) raises a related question about who actually uses force.

## Sources and checks

J. G. Jorgensen (1980), *Western Indians*, W. H. Freeman, via [D-PLACE WNAI v3.2](https://doi.org/10.5281/zenodo.17602055), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). This noncommercial analysis reports new aggregate calculations. The [script](feuds.py) checks hashes of the public survey and language files in memory. [Output](feuds.txt) reports positive/known counts followed by lower and upper counts over all records. The script checks the northern bounds using both exhaustive enumeration and a separate calculation that tracks possible table counts after adding each record.

I used cases 1–34 and 35–90 except 79. These are survey regions including inland fisheries. The [codebook](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/codes.csv) supplies fish availability (135), fishing-site ownership (271 above 1), duels (352 above 1), poaching motive (360 code 3), offensive and incoming raids (361 and 362 code 3), and warfare absent (364 code 1). I follow the short label for 271 code 1 because its long text conflicts with it. Code 11 mixes forms. The output also drops that code and substitutes gathering and hunting rights in separate checks. Missing entries vary freely, without enforcing consistency across different questions.

```sh
python3 feuds.py > feuds.tmp
diff -u feuds.txt feuds.tmp
lean +leanprover/lean4:v4.36.0 Feuds.lean
```
