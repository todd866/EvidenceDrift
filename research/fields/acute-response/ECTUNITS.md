# What does 43% mean in the pregnancy ECT evidence?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FECTUNITS.md). Please use public evidence only.

The [long RISEUP-PPD guideline, pages 93–94](https://www.ordineregionaledellaprofessionediostetricadellemarche.it/wp-content/uploads/2024/01/riseupppd_clinicalpracticeguidelines.pdf#page=93) lists percentages for obstetric and fetal complications without making their denominators clear. The **43%** beside fetal cardiac arrhythmia and bradycardia comes from **15 of 35 reported fetal or infant events**. It cannot tell a pregnant patient her chance of experiencing that complication.

## Reconstructing the denominator

[Leiknes et al., Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4305619/#Tab4) summarises 67 publications with 169 ECT-treated pregnant women and 148 fetal or infant records in the relevant denominators. The authors separately tabulate 68 maternal and 35 fetal or infant events. The longer guideline carries forward the following event shares.

| Category | Source count / events | Guideline figure | Count per 100 records |
|---|---:|---:|---:|
| Vaginal bleeding | 8/68 | 12% | 4.73 |
| Uterine contractions | 16/68 | 24% | 9.47 |
| Abdominal pain | 6/68 | 9% | 3.55 |
| Miscarriage | 5/68 | 7% | 2.96 |
| Preeclampsia | 2/68 | 3% | 1.18 |
| Premature labour | 19/68 | 28% | 11.24 |
| Fetal cardiac rhythm events | 15/35 | 43% | 10.14 |
| Neonatal respiratory distress | 1/35 | 3% | 0.68 |
| Fetal malformations | 7/35 | 20% | 4.73 |

The last column illustrates the denominator change. **Do not substitute those numbers as patient risks.** People can contribute multiple events. These selected reports mix diagnoses, eras and monitoring practices. There is no comparable untreated group here. Neither a population incidence nor an excess risk attributable to ECT follows. The long guideline also repeats a 5% figure for a developmental category where the source prints 2 of 35, or 5.71%. The mortality estimates require separate denominators.

The [journal guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC12550661/#tbl5) reports broader ranges and omits the specific 43% figure. The calculation above does not validate or invalidate those ranges. Its ECT recommendations R26 and R27 concern treatment-resistant or life-threatening severe illness. The panel explicitly invokes clinical experience and the consequences of delayed treatment.

## What the panel decided under uncertainty

Across all 44 numbered journal recommendations, 14 have a strong label, 16 weak, 11 no recommendation and three a good-practice designation. Of the 14 strong labels, one has high evidence quality, five moderate, four low, three very low and one (R14) no displayed quality symbols. Seven strong decisions rest on low or very low grades, including **both** ECT recommendations and antidepressant decisions in opposing directions.

For example, R3 advises against antidepressants to prevent postpartum depression in women with prior depression. The [prevention review](https://www.cochrane.org/evidence/CD004363_antidepressant-medication-preventing-postnatal-depression) covers two small trials and leaves efficacy uncertain. R20 supports treatment of existing postpartum depression after individual assessment. Prevention and treatment answer different questions. R13 separately addresses stopping ongoing medication. An automated summary that discards the indication can turn those three judgements into contradictory instructions.

A strong recommendation can reflect the stakes of waiting, alternatives and patient preferences. That distinction is why the audit records recommendation strength, evidence quality, clinical indication and the denominator of each harm estimate separately. See also [the severity attribution check](SEVERITYCLAIM.md).

## Checks

[Replay](ectunits.py) takes the journal guideline and Leiknes PMC XML files, verifies one entry for each R1–R44, checks both event totals against the component counts and reports all 14 event categories. Matching the longer guideline was manual. SHA-256 pins in input order are `d511728cf1552eb99bf5ffbb2cc12b8730bf27380c7b7ce627c4fc3923ddf073` and `58aa7928f162a1302385ea8b4545b52abdae31bb7cdd2d86a7573cf4900fed06`. Long guideline PDF `b63213efc5cefd596f10fe22c09e68c2916b68e79d5f16fc5f2e9abc7233ea65`.
