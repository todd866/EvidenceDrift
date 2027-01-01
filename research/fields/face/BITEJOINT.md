# How much bite force survives a jaw joint constraint?

> **Working table audit · open for review.** AI-assisted comparison of published finite element results. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Molar%20joint%20forces). These are model reactions under assigned muscle loads.

The reconstructed *Homo habilis* skull KNM-ER 1813 loses a larger share of its simulated molar bite than any of seven recent human models when the muscles on the side opposite the bite relax enough to avoid pulling the biting-side jaw joint apart. **Even after that adjustment, it generates more bite force per unit of the original muscle force budget than any of the seven.** The skull can transmit force efficiently and still face a substantial constraint on how it recruits muscles.

This matters for histories linking facial gracility to [food preparation](MILLING.md), group provisioning and [protection against blows](HALLEFIXED.md). If processing food changes how often people need high forces at the back teeth, it could change the value of jaw geometry even where local [brow strain](BROWBITE.md) stays low. The model cannot recover how often such bites occurred, what foods were available or which activities selected for a ridge.

## What is new in the fossil comparison?

[Ledogar and colleagues (2025)](https://doi.org/10.1098/rsos.241879) explicitly describe adding a new fossil model to previously constructed comparators. I matched the recent human rows in Table 1 to [the 2016 paper](https://doi.org/10.7717/peerj.2242), Tables 9 and 11. The seven models span deliberately selected shapes. They appear under two sets of loading assumptions, using human or chimpanzee muscle baselines.

Across 26 matched starting or final rows, **all 66 reported muscle and bite forces match exactly**. Of 40 working-side joint reactions, 39 agree within 0.05 N, the half-step for rounding to tenths. The newer comparison adds evidence about the fossil. Counting the modern skulls twice would inflate the apparent sample. The match checks published forces, without establishing identity of every mesh element or strain.

## Two discrepancies in one comparator

I checked the XML against the printed pages of the [2016 PDF, pp. 25 and 30](https://pmc-oa-opendata.s3.amazonaws.com/PMC4975005.1/PMC4975005.1.pdf#page=25) and [2025 PDF, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC12014231.1/PMC12014231.1.pdf#page=6).

* Under human loading, the final MALP joint reaction is −0.99 N in 2016 and +1.0 N in 2025. Negative means tension. Both rows give 800 N total muscle force and 510 N bite force. The change crosses zero and exceeds a rounding difference. The tables alone cannot settle the sign.
* Under chimpanzee loading, the final MALP row shows a 30% balancing-side cut in 2016 and a 25% cut via footnote g in 2025. If the two sides start equal and only one changes, the reduction is twice the fractional fall in total input. A drop from 2,986 to 2,538 N implies 30.01%. The earlier intermediate row gives 2,613 N at 25%, consistent with that accounting. I favour 30% for the final row.

Using the labels as printed, the inferred MALP cut at zero reaction moves from 10.52% to 9.52% under human loading and from 25.25% to 21.04% under chimpanzee loading. The first 2016 estimate extrapolates slightly past the last simulated point because the printed force is still negative. Using force totals instead of the later chimpanzee label restores 25.25%. Neither discrepancy changes which model sits beyond the modern range.

## Comparing the same constraint

I interpolated linearly from symmetric activation to the last adjusted run, stopping when the working joint reaction reaches zero. If the initial reaction is already compressive, the cut is zero. For nine intermediate runs in 2016, predicted reactions differ from printed values by at most 0.01 N and bites by at most 0.67 N. This checks the arithmetic against the simulations. Living muscles may follow other recruitment paths.

| Loading baseline and model, 2025 rows | Balancing side cut | Original bite retained | Bite divided by original muscle input |
|---|---:|---:|---:|
| Human, seven recent skulls | 0–12.95% | 93.56–100% | 52.58–63.30% |
| Human, KNM-ER 1813 | 15.90% | 92.13% | 66.08% |
| Chimpanzee, seven recent skulls | 8.23–26.88% | 86.52–95.78% | 54.34–62.28% |
| Chimpanzee, KNM-ER 1813 | 42.73% | 78.57% | 64.77% |

The final column keeps the original assigned input as denominator. The paper's mechanical advantage divides by the input actually used. Using the last published runs directly also preserves the ranking. The fossil reaches 64.62% against a modern maximum of 63.06% under human loading, and 63.84% against 60.85% under chimpanzee loading. Those margins are small enough that model assumptions matter. The two baselines share geometry, and the fossil and modern skulls can differ in assigned bone properties. One reconstruction cannot establish a species distribution, habitual diet or absolute in-life bite strength.

## Reproduction

Run `sh research/fields/face/replay_bitejoint.sh` from the repository root. The [replay](replay_bitejoint.sh) retrieves two pinned open XML articles. The [reader](bitejoint.py) matches published model labels, decodes table-specific footnotes and prints [both versions of the comparison](bitejoint.txt). [Tests](test_bitejoint.py) cover interpolation, extrapolation, initial compression and label alignment. [Lean](BiteJoint.lean) checks that keeping at most 85% of total input implies cutting at least 30% on one side under equal initial force and a fixed opposite side. The proof does not identify a correct joint reaction or validate biology.
