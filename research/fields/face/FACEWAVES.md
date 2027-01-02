# Did later generations have younger facial proportions?

> **Working reanalysis · open for review.** AI-assisted analysis of published group means. Gemini reviewed the design. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new). The most useful additions would be examiner calibration across surveys, exact ages and within-group covariance.

**In one Polish city, the answer depends heavily on nose height.** At ages 16–18, a combination of six measurements moved toward the proportions of younger children across 35 years. Removing nose height left little movement in that direction when a separate survey defined the age comparison. A difference was already present by ages 4–6.

[Perenc, Radochońska and Błajda (2017)](https://journals.ur.edu.pl/ejcem/article/view/11671) report surveys of 9,041 children and adolescents in Rzeszów in 1978/79, 1993/94, 2003/04 and 2013/14. They describe several changes including reduced nasal height. We ask how far the joint change follows an earlier age pattern, building on [regional differences in development](FACETEMPO.md).

![Same-age percent changes in head, face and nasal measurements across 35 years](facewaves.svg)

## The change at matched ages

Geometric means of the three age-specific means at 16, 17 and 18, expressed as percentage change from the first survey to the last, before removing overall size.

| Measurement | Boys | Girls |
|---|---:|---:|
| Head length | +1.29% | +0.80% |
| Head width | −3.27% | −4.06% |
| Face height | −2.45% | −6.53% |
| Face width | −0.68% | −0.38% |
| Nose height | −15.41% | −14.79% |
| Nose width | +0.10% | +3.36% |

For example, at age 18 nasal height was 60.9 and 52.2 mm in the first and last boys' surveys, and 56.6 and 49.0 mm for girls. Even setting nasal height aside, two ratios point different ways. Face height divided by face width rose between ages 4 and 18 in the first survey and fell across surveys at 18. Nose width divided by head width rose in both comparisons. Both patterns hold for each sex under rounding by 0.05 mm. These are ratios of means.

## How much points toward younger proportions?

Define a unit of change separately for each sex using the difference between ages 4–6 and 16–18 in **1993/94**. This keeps the reference sample separate from both surveys being compared. A score of −1 would mean a shift along that direction as large as the entire age contrast, toward the younger end. Other changes perpendicular to this direction can coexist. The score has no conversion to years.

| First to last survey | Boys, six measures | Girls, six measures | Boys, omit nose height | Girls, omit nose height |
|---|---:|---:|---:|---:|
| Ages 4–6 | −0.232 | −0.343 | +0.058 | +0.101 |
| Ages 16–18 | −0.501 | −0.605 | +0.020 | −0.071 |
| Older shift minus younger shift | −0.269 | −0.262 | −0.037 | −0.172 |

The younger and older groups are different children. Subtraction removes a fixed proportional offset shared across ages in each measure. Age-dependent measurement differences survive it. The girls' five-measure contrast deserves follow-up even though their later teenage score alone is close to zero.

**Sensitivity.** Using 1978/79 to define the age direction gives teenage scores of −0.460 and −0.580. Omitting nose height gives −0.027 and −0.198. Omitting any other single measure leaves scores at or below −0.450 and −0.565 respectively. Across all four reference surveys the full scores range from −0.501 to −0.432 for boys and −0.605 to −0.532 for girls. The [report](facewaves.txt) also gives comparisons with the intermediate surveys and a shorter age interval.

## Calculation and limits

For each sex, survey and age band, average log measurements over ages with equal weights, then subtract the mean across the retained dimensions. This removes a common multiplicative size factor. For a survey difference D and reference age difference G in those coordinates, the score is (D · G)/(G · G). Recalculate both vectors after dropping a measurement. The report's aligned percentage is the squared cosine between vectors. Neither this fraction nor the score estimates variation among individuals.

The [source tables 1–12](https://journals.ur.edu.pl/ejcem/article/download/11671/10505#page=3) give means. A log of a group mean can differ from a mean of individual logs. The age contrast compresses a potentially curved trajectory. The paper describes a common measurement tradition and recruitment difficulties in the last survey. Changes in participation, migration, nutrition, landmark placement or examiners could contribute. The large shift in nasion-to-subnasale height makes consistent landmark definitions and repeatability especially important. Neither independent extraction nor rounding checks address sampling error.

Slower development is one possible history. An early shift in nasal proportions followed by different growth, or changes in how landmarks were measured, could also generate these averages. These samples end at 18 and cannot establish persistence at 35, genetic or epigenetic transmission, or a trend across all populations.

## Reproduce

Run `sh replay_facewaves.sh` here with curl, sha256sum, uv and elan. [Replay](replay_facewaves.sh) pins the PDF and parser, checks the chart and report, and runs [four tests](test_facewaves.py) and [Lean](FaceWaves.lean). [Python](facewaves.py) reads 720 means in text order. The tests independently sort words by page position using the same PDF library. Lean verifies the fixed ratio comparisons with rounding bounds. No inference about causes is formalised.
