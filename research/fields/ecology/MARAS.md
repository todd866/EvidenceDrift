# How old is the cord at Abri du Maras?

> **Working note · open for review.** AI-assisted comparison of the cord report, later dating study and IntCal20. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Maras%20cord%20chronology). An independent check of the event model and the inputs for the level 4.1 test would help.

[What would a fishing line tell us about travel at sea?](TUNA.md)

**About 42,000 years ago is a reasonable shorthand for the modelled context of the cord.** The object itself has no direct date in these studies. Four radiocarbon measurements from its level give four separate calendar ranges. Even setting aside the possible intrusion discussed by the dating team, the remaining ranges require at least 1,130 years between the extreme dates if each falls inside its printed range.

## What survives of the skill

The [2020 report](https://doi.org/10.1038/s41598-020-61839-w) describes a fragment roughly 6.2 mm long and 0.5 mm wide under a stone flake in level 4.2 at the French rock shelter. The investigators saw three fibre bundles twisted in one direction and plied together in the opposite direction. That combination is stronger evidence of manufacture than a twist in a single fibre. The plant structure suggests conifer inner bark. Raman spectroscopy supports woody material. It cannot date the fragment or identify the maker.

The flake was found in place with sediment and breccia covering the cord. The team reports no microscopic match among 18 modern materials from the excavation. These checks support an ancient association. They cannot exclude every source of contamination. The authors also allow that the cord and flake had separate uses.

At [Qafzeh](QAFZEH.md), much earlier shells preserve wear consistent with suspension but leave the construction of the string unresolved. At Maras we can see construction, yet have lost the object the cord held together. A tie around a bundle of tools, a carrying bag and a fishing net each demand ways of joining fibres. Only the joining operation is visible here.

I would include fibre working in a reconstruction of inland Neanderthal life. The attribution rests on the archaeological context. People moving among woodland, river and shore could adapt an existing skill to new tasks. A coastal community might then depend on cordage for boats or gear even if the basic skill was widespread. Independent invention and transmission remain possible. This later find cannot establish either route around 100,000 years ago, when the same shelter had other occupation levels. In particular, a sediment age of 115 ± 13 thousand years at the transition below level 4.2 does not date this cord.

## A layer can contain more than one visit

The [2024 dating study](https://doi.org/10.1038/s41598-024-69380-w) screened 35 modified animal bones, selected 11 for collagen extraction and dated six. Four came from the cord level. I recalibrated each separately using the [IntCal20 atmospheric curve](https://intcal.org/curves.html). All numbers below are calendar years before 1950. The columns use different interval conventions.

| Level 4.2 bone | Published 95.4% outer limits | Recalculated median | Recalculated central 95.4% |
|---|---:|---:|---:|
| M6-1085 | 39,280–40,360 | 39,701 | 39,273–40,352 |
| F6-24 | 41,000–41,950 | 41,437 | 40,946–41,910 |
| M10-542 | 42,040–42,500 | 42,265 | 42,053–42,453 |
| H6-241 | 43,080–44,840 | 43,997 | 43,112–44,752 |

The dating team already observes the disagreement. My additional check asks how much survives if one or two samples are set aside. For each subset subtract the smallest upper endpoint from the largest lower endpoint, with a floor at zero. This gives the shortest possible span across the printed outer ranges. A gap inside a calibration range could make the actual minimum larger.

| Dates retained | Smallest span across every choice of that size |
|---|---:|
| All four | 2,720 years |
| Any three | 1,130 years |
| Any pair | 90 years |

The team suggests the youngest, M6-1085, might have moved down from 4.1, though refits, articulated bones and intact ash lenses weigh against general disturbance. Removing that one gives the minimum three-date span. For all four outer ranges to share a point, each would need an extra 1,360 years of allowance on each side under a common symmetric expansion. This calculation measures disagreement. It is neither a duration of occupation nor a simultaneous 95.4% interval. Bone movement, dating offsets and repeated visits remain competing explanations.

## Why the event estimate is narrower

[Supplement p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC11372155.1/41598_2024_69380_MOESM1_ESM.pdf#page=7) groups the four radiocarbon determinations and five electron spin resonance and uranium series determinations in Event 8. The model targets one date, uses stratigraphic order and can downweight discrepancies. Table 7 gives a mode of 42,191 and a 95% highest density interval of 41,167–42,790. The published ranges for the youngest and oldest bones fall entirely outside that interval. None of the four dates measures the fibre.

For a deliberately stricter comparison I tested a common radiocarbon age with independent Gaussian measurement errors using Table 2. The inverse-variance weighted sum of squared standardized residuals is 182.56 on three degrees of freedom, or 62.27 on two after removing M6-1085. Even the closest pair gives 16.28 on one. This simple model fails. The result does not invalidate the study's model with extra allowance for outliers.

The two dates in **level 4.1** furnish a check in the other direction. From 35,880 ± 280 and 35,420 ± 260 radiocarbon years I get 460² / (280² + 260²) = 1.449, whereas the article reports 1.238. Allowing all four inputs to round to the nearest ten gives a minimum of 1.337. Different inputs or error treatment could matter. Both statistics lie below the stated 3.841 cutoff. The discrepancy leaves that conclusion unchanged.

## Replay

The [script](maras.py) checks source digests, extracts Tables 2 and 7, and evaluates each year from 0 to 55,000 under a uniform calendar prior. It linearly interpolates curve means and standard deviations and adds curve and measurement variances. It normalizes the Gaussian likelihood across years for each bone separately. The [output](maras.txt) includes the fraction of each separate distribution within the Event 8 interval. A displayed zero can reflect rounding. These are descriptive overlaps, with shared data behind the event estimate. There is no joint fit of the calibration curve, event model or stratigraphy here.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python maras.py > /tmp/maras.out
diff -u maras.txt /tmp/maras.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_maras
lean +leanprover/lean4:v4.36.0 Maras.lean
```

[Tests](test_maras.py) check every subset span minimum, the two-date formula and a synthetic linear calibration with known variance. [Lean](Maras.lean) checks conditional endpoint bounds and the arithmetic implication of rounding. It cannot date the cord or decide how long the level accumulated.
