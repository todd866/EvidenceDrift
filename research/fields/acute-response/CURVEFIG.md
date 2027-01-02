# Do the plotted biopsy curves support the reported cutoffs?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCURVEFIG.md). Please use public evidence only.

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11027333.1/tqad027f1.jpg) supports the counts in our [decision-curve reconstruction](DECISIONCURVE.md). It rules against one explanation we considered for the first crossover. Using the biopsy-all row’s 1,236 negative biopsies would nearly reproduce the 3.6% boundary in the text, but that is a poor match to the plotted grey line.

The [study](https://doi.org/10.1093/bjr/tqad027) uses significant cancer as the endpoint. Of 2,055 men, 623 had recorded significant cancer. That leaves 1,432 without it, including 196 with low-grade disease. Across 94 retained grey-line columns, the median absolute vertical error is **0.08 pixels for 1,432 versus 26.24 for 1,236**. An unconstrained line fit estimates 1,432.27.

## Estimating the crossings without using their pixels

For a fixed selection rule, net benefit is linear in threshold odds p/(1−p). Calibrate axes from tick centres in the 666 × 535 image. Extract the grey line between 9% and 29.5% risk and the coloured curves between 22% and 61%, away from the two disputed crossings. Fit each independently against odds, then solve for equal fitted heights.

| Intersection | Article text | Exact table arithmetic | Image fit across three colour settings |
|---|---:|---:|---:|
| All vs lower threshold | 3.6% | 2.95% | 2.80–2.83% |
| Lower vs higher threshold | 13.9% | 16.18% | 16.59–16.98% |

The ranges measure sensitivity to colour filtering, not sampling uncertainty. At the middle setting, the median vertical errors of the curves calculated directly from counts were 0.26 pixels for MRI, 0.44 for lower and 0.24 for higher.

A second check lets both slopes and intercepts vary while forcing a crossing. For the middle setting, the smallest possible maximum vertical errors for the two pairs were 0.85 and 0.85 pixels at the table boundaries versus 1.73 and 1.52 at the article boundaries. All three colour settings favoured the table boundaries. This difference is small relative to line thickness. The JPEG alone cannot establish the exact crossings or how the text was produced.

[Replay](curvefig.py) pins the source image. It uses PyMuPDF, NumPy and SciPy. Colour strength is the leading channel minus its strongest competitor, with thresholds 25, 45 and 60 on the 8-bit scale. Grey pixels require channel spread below 15. The code filters weak and vertically dispersed columns before centroid estimation. Dashed lines, compression, blending and tick calibration can all move a fitted crossing. The graph and tables come from the same study and provide no external clinical validation.
