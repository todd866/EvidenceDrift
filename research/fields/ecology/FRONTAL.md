# A larger face, but which part of the brow?

> **Working reconstruction · open for review.** AI-assisted comparison of published means and historical skeletal collections. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Facial%20size%20and%20brow). These results describe measurements in particular collections. They cannot diagnose behaviour or identify anyone’s ancestry.

There is a tempting sequence of observations in Tierra del Fuego. The northern skeletal series has [more reports of violent injury](FUEGIAN.md). A [comparison of 176 crania](https://doi.org/10.1002/ajpa.23207) describes differences in size and robusticity between terrestrial hunters and canoe users. A [later facial study, Tables 1, 2 and 7](https://raed.academy/documentos/academicos/Functional-adaptation-JAAS_Daniel-Turbon-Borrega-cmpr.pdf) gives the Selk’nam series a higher average size score than the Yámana series in both sexes.

**The later study's 17 measurements leave out both the arch over the eye and the projection between the eyes.** I tested whether the published facial pattern could nevertheless tell us which series would have the more prominent brow. In a separate archive the answer depends on which part of the brow we mean.

## How well does the resemblance travel?

I took the pattern in the 2021 table and looked for it in the [William W. Howells archive at Tennessee](https://volweb.utk.edu/~auerbach/HOWL.htm). In each pair of collections I picked out the one with the larger average facial size score. I kept pairs where that collection also had lower averages for both size-adjusted angles, as in the Fuegian comparison. Then I checked the actual brow measurements.

| Recorded sex, at least 20 crania per side | Matching pairs | Larger face has greater arch projection | Greater midline projection | Both greater |
|---|---:|---:|---:|---:|
| Male | 173 | 107 (62%) | 144 (83%) | 91 (53%) |
| Female | 129 | 65 (50%) | 103 (80%) | 57 (44%) |

The larger-faced collection more often has a prominent midline. For the arch in the female series the count is almost evenly split. These are comparisons of means. Collections recur in many pairs and the pairs carry no independent votes about the evolutionary cause. Matching only the directions of three differences is a loose analogy. **The archive supplies no direct estimate of the Fuegian brow difference.**

The two projections could tell different histories even within one community. Growth of the central face could move the bridge of the nose relative to the forehead. The position of the arch relative to the eye could change separately. For a protective interpretation the latter matters because the [surface that makes contact first](../face/ADVANCE.md) also depends on eye position and the direction of a blow. Neither projection measures bone thickness.

## What the size adjustment contributes

Table 1 lists 46 and 39 male crania and 21 and 32 female crania respectively. Below are differences of means from Table 7, Selk’nam minus Yámana. The study centres a standardised measurement by subtracting an individual size score. Adding the size difference back recovers the implied difference before that centring, assuming common scales and the same cases across columns.

| Sex | Size | Centred nasion angle | Centred zygomaxillary angle | Restored nasion angle | Restored zygomaxillary angle |
|---|---:|---:|---:|---:|---:|
| Male | +0.35 | −1.15 | −0.43 | −0.80 | −0.08 |
| Female | +0.54 | −1.77 | −0.56 | −1.23 | −0.02 |

The nasion angle describes a triangle joining the nasal root, skull base and front of the upper jaw. The other angle describes the upper jaw across the face. The second contrast nearly disappears when restored. Rounding each mean to two decimal places allows up to 0.02 uncertainty in each restored difference, before sampling uncertainty. These are score units, not degrees. Subtracting the same size score from an angle and a length makes a larger face look different in the centred angle even when the original angle is unchanged. The centred score still answers a question about proportions.

This matters in the archive. Requiring both original angles to be lower leaves 54 female pairs. The larger face has greater midline projection in 47 and greater arch projection in 24. If I leave out the nearly unchanged second angle and require only a lower original nasion angle, those counts become 78 and 59 out of 144. With size alone they are 185 and 144 out of 300. **Even the strong midline pattern depends on which resemblance we require.**

## Can a fitted model do better?

I also held out each pair together, fitted linear regressions on all other collections of the same recorded sex and predicted which of the pair had the larger mean projection. Here every eligible pair counts, including those with different facial patterns. A tie earns no credit.

| Outcome | Pairs | Size alone correct | Size and two centred angles | All 17 measurements |
|---|---:|---:|---:|---:|
| Male arch | 378 | 211 | 239 | 238 |
| Male midline | 378 | 247 | 280 | 308 |
| Female arch | 300 | 144 | 164 | 204 |
| Female midline | 300 | 185 | 217 | 236 |

One male midline comparison has an observed tie. Using all collections regardless of sample size gives the same broad pattern. In a separate check holding out one collection at a time, the three scores reduce individual squared error relative to a training-sex mean by 5.86% and 3.63% for the male and female arch, compared with 14.48% and 13.93% for the midline.

A concrete example comes from withholding all three comparison collections shared by name with the facial study. In the male Greenland and Santa Cruz Island series the three-score model predicts mean arches of 6.41 mm in both to two decimal places. The recorded means are 5.70 and 6.76 mm. Similar predicted brow profiles can conceal an appreciable difference between two communities with maritime histories.

## Which history fits?

I would keep open the possibility of local protection against blows. The evidence that initially made the Fuegian comparison look persuasive is also consistent with a larger face, different proportions and an excess of armed encounters. In the regional review, even the possible wrestling injury was to the forearms. An alternative account based on chewing loads or growth still owes us an explanation of where bone was deposited and why. The [ancestry evidence](CHANNELS.md) gives another reason to ask how long families had followed a given livelihood.

A useful reconstruction would follow three histories in parallel. What did children eat and do while their faces grew? Which families moved between communities? What were the consequences of refusing a contest, and how often did a contest put the eye at risk? The collections tell us some of the first two histories indirectly. They leave the third largely open.

## Reproduce

Run `sh replay_frontal.sh` here with curl, uv and Lean via elan. The [replay](replay_frontal.sh) verifies the archive digest, compares [results](frontal.txt), runs [tests](test_frontal.py) and checks the [centring and rounding arithmetic](Frontal.lean). [Python](frontal.py) includes the four published summary rows in hundredths. The earlier 176-cranium comparison is cited at abstract level. The score calculation concerns the separate 2021 presentation.

I used the 17 variable codes in Table 2, including BNL and BPL as distinct archive fields despite their repeated textual description. Within each training set I standardised each field by its mean and sample SD, averaged the 17 scores for size and subtracted size from NAA and SSA. This is an analogue of the published method. The standardisation reference and individual Fuegian measurements cannot be recovered from Table 7. The angle differences after restoring apply only to the stated centring convention.

The 2,524 main-file records have 30 distinct collection strings among males and 26 among females. I used the file labels as supplied, including separate regional labels. Sex was estimated from the skull and may reflect features being predicted. I retained zero measurements for the midline. SOS measures the arch and GLS the midline. No raw records are redistributed. The comparisons are descriptive and share an observer, sampling history and many specimens across calculations.
