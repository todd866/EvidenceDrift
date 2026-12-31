# How quickly did people build up the shell deposit at Ysterfontein?

> **Working note · open for review.** AI-assisted reanalysis of an archived age model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Ysterfontein%20deposition). The endpoint summaries are available. The joint age draws are missing from the worksheet.

[Neanderthal coastal use at Figueira Brava](BRAVA.md)

**The strongest evidence for sustained use of this shore survives a stricter choice of layers.** At Ysterfontein 1 on South Africa's west coast, the shell-rich section attributed mainly to people spans about 1,102 years on the published mean age curve. Its 1.25 metres of deposit imply **1.13 metres per thousand years**. The storm-reworked base gives an even faster rate. Thickness alone is a poor measure of human activity.

The [dating study](https://doi.org/10.1073/pnas.2020042118) puts the shore within about 3 km of the shelter even under its low sea-level scenario near abandonment. The researchers describe continued access to intertidal food as the shoreline shifted and little change in the relative abundance of key shellfish. Repeated trips from a mobile camp could produce this record. So could people who lived at the coast and shifted their camps as local conditions changed. The evidence supports recurring use of a productive shore around 116,000 to 115,000 years ago. It cannot tell us whether the same households stayed through the year, controlled access or used boats.

## Which deposits are we timing?

The paper describes layer groups 12 through 6 as a dense midden of almost entirely human origin. The underlying group 13 includes material reworked by storms. Groups 5 through 1 show changing human activity and possible contributions from hyenas. I used [Dataset S1E in the Caltech archive](https://authors.library.caltech.edu/records/5htnq-q9f09) to compare the intervals. The age model uses ostrich eggshell dates and assumes age increases with depth. It extrapolates through the undated basal layer.

| Depth below surface | Interpretation | Mean span in years | Metres per thousand years |
|---|---|---:|---:|
| 0–380 cm | Entire grid including topsoil | 2,426 | 1.57 |
| 25–380 cm | First group 1 grid point to base | 2,303 | 1.54 |
| 25–275 cm | Excluding most obvious basal reworking | 1,885 | 1.33 |
| 150–275 cm | End of group 5 to last group 12 grid point | 1,102 | 1.13 |
| 155–275 cm | Both endpoints within the dense midden | 1,009 | 1.19 |
| 280–380 cm | Inside group 13 | 398 | 2.52 |

Moving the dense section's upper endpoint between 150 and 155 cm and its lower endpoint between 275 and 280 cm gives **1.13–1.21** on the mean curve. At finer resolution, equal 20 cm windows inside 155–275 cm range from 0.57 to 2.34. Nearby windows overlap and the dated horizons are sparse. These local slopes cannot identify a rush of settlers or a hiatus.

The reported whole-site rate of about 1.7 follows from dividing 3.8 m by 2.3 thousand years. The 25–380 cm endpoints closely reproduce the stated mean span and the rounded outer ages of 113.1 and 119.9 thousand years ago. Those endpoints are 3.55 m apart. Using 3.8 m with dates from the full grid gives 1.57 instead. These calculations show the effect of aligning lengths and ages. The exact boundary convention behind the published summary remains uncertain.

## How strong is the comparison with Klasies?

In the [archived paper, Table 2](https://authors.library.caltech.edu/records/5htnq-q9f09/files/e2020042118.full.pdf), the Klasies River Mouth row gives 20 m of deposit and a duration of 65 thousand years. That reproduces the quoted 0.3 m per thousand years. Its displayed endpoints of approximately 101 and 66 thousand years ago instead span 35 thousand years, giving 0.57. The text separately cites a previous estimate of 0.3 or less and notes conflicting dates. Neither calculation settles the Klasies chronology. The table also reverses the order of the mean and interval labels for the Ysterfontein rates relative to the prose and arithmetic. Shorter durations give higher rates.

Both Klasies readings remain below the dense section's central estimate. They differ substantially in how much support we can guarantee from the Ysterfontein model summaries alone.

| Fixed comparison rate | Critical duration for 1.25 m | Lower bound from mean | Lower bound from quantiles |
|---|---:|---:|---:|
| Blombos upper M2, 0.12 | 10,417 years | 89.4% | 95.0% |
| Klasies using 65 thousand years, 0.308 | 4,063 years | 72.9% | 87.5% |
| Klasies using 35 thousand years, 0.571 | 2,188 years | 49.6% | 47.5% |
| One metre per thousand years | 1,250 years | 11.8% | 7.5% |

Each percentage bounds the fraction of model histories in which the dense section accumulated faster than a **fixed** comparator. These are conservative bounds conditional on the published summaries. A lower bound of 49.6% leaves the actual fraction unresolved. Comparator uncertainty, compaction, varying sediment inputs, erosion and different averaging intervals all matter for the historical comparison.

## Why subtraction needs care

Subtracting endpoint means gives the mean duration regardless of correlation. Dividing thickness by that result gives the rate along the mean curve. Averaging the rate across age histories would require more information. In particular, the difference between the deepest 97.5th percentile and shallowest 2.5th percentile gives a conservative upper limit on duration, without identifying its 95th percentile.

For the 150–275 cm section, the base age is at most 117,342.2 years in about 90% of draws. The top age is at least 113,990 years in about 97.5%. At least 87.5% meet both conditions if we take the reported quantiles as exact. Their duration is at most 3,352.2 years, shorter than 4,062.5 but potentially longer than 2,187.5. This argument allows the two ages to move together. The program checks all printed quantile pairs. The mean bound uses Markov's inequality for nonnegative durations. Neither bound includes age-model misspecification or uncertainty from finite simulation and rounding.

The [seasonal record at Klasies](SEASONS.md) answers a different question about when shellfish were taken. The [Blombos comparison](BLOMBOS.md) shows that shell density and other evidence of occupation can move in opposite directions. A coastal history has to allow all three quantities to vary separately.

## Reproduction

[Code](yster.py) · [Results](yster.txt) · [Tests](test_yster.py) · [Lean checks](Yster.lean). The code verifies the archived PDF and workbook by SHA-256, checks the printed Klasies row and grid labels, and recomputes from the published summaries. It does not refit the dating model. Lean checks the overlap and duration inequalities under the stated inputs.

```sh
uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python yster.py > /tmp/yster.out
diff -u yster.txt /tmp/yster.out
uv run --python 3.13 --with openpyxl==3.1.5 --with pymupdf==1.28.2 python -m unittest test_yster
lean +leanprover/lean4:v4.36.0 Yster.lean
```
