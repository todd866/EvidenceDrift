# How much bone sits in front of the frontal sinus?

> **Working analysis · open for review.** AI-assisted reanalysis of published CT summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Frontal%20wall%20measurements). A within-person correlation for wall thickness would resolve the main statistical uncertainty.

A projecting brow can enclose an air space. The thickness of the wall facing an impact matters for how it bends. The size of the space matters for how far the wall spans between supports. To reconstruct a face that could protect the eye while economising on bone, we need both measurements at the place of contact.

I found measurements close to the midline in a study of 60 adults. **The reported male mean wall thickness exceeded the female mean on both sides. A deeper sinus alone cannot account for the full right-side difference under a common linear adjustment.** How precisely this sample estimates a population difference depends on a missing measurement of how the two sides vary together.

## Where the measurements came from

[Al-Ebiary and colleagues (2020), pages 1144–47](https://applications.emro.who.int/imemrf/336/Med-J-Cairo-Univ-2020-88-3-1143-1156-eng.pdf#page=2) examined CT scans of Egyptian adults with clear sinus anatomy. Each of three age bands contributed ten men and ten women. The study excluded facial fractures and several conditions affecting the sinuses. It measured the front wall in sagittal images at the orbital roof, 10 mm to either side of the midline. Sinus depth was the maximum front-to-back dimension. The two measurements need not follow the same line.

| Measurement in mm | Men, mean ± SD | Women, mean ± SD | Mean difference |
|---|---:|---:|---:|
| Right wall | 3.50 ± 1.09 | 3.04 ± 0.77 | 0.46 |
| Left wall | 3.70 ± 1.27 | 3.27 ± 0.87 | 0.43 |
| Right depth | 20.01 ± 9.45 | 17.66 ± 7.69 | 2.35 |
| Left depth | 22.24 ± 8.13 | 18.02 ± 6.72 | 4.22 |

A [separate CT series of 150 people](https://pubmed.ncbi.nlm.nih.gov/20335041/) found the lowest average wall thickness at those same lateral offsets, 2.9 mm on the left and 2.6 mm on the right. Sampling this strip could miss thicker support nearby. The Egyptian study reports 3 mm slice thickness. That describes sampling through the plane of the image. It supplies no estimate of the error in an in-plane wall measurement. Neither comparison establishes how external projection predicts local thickness.

## Two sides of one head

Table 3 pools 60 sides per sex. Using its rounded means and standard deviations in an independent two-sample test reproduces p = 0.0193. There were 30 people per sex. I used the side summaries from Table 2 to ask what a comparison of each person's two-side average would give.

For each sex the variance of that average is (right variance + left variance + 2r × right SD × left SD) / 4. Divide each variance by 30 and add to get the squared standard error of the difference. Here r is an assumed within-sex correlation between sides, common to both groups for illustration. I used a pooled two-sided t comparison with 58 degrees of freedom.

| Assumed r | Mean gap, mm | 95% interval, mm | p |
|---:|---:|---:|---:|
| 0 | 0.445 | 0.073 to 0.817 | 0.020 |
| 0.25 | 0.445 | 0.029 to 0.861 | 0.036 |
| 0.50 | 0.445 | −0.010 to 0.900 | 0.055 |
| 0.75 | 0.445 | −0.046 to 0.936 | 0.075 |
| 1 | 0.445 | −0.080 to 0.970 | 0.095 |

The interval first touches zero at r ≈ 0.433. Table 6 gives 0.611 for the length of the frontal recess, a different structure. Borrowing it for the wall would be an unsupported assumption. The printed data leave both a small and a substantial difference plausible.

I repeated the calculation for all six measures. Height and depth cross p = 0.05 at correlations near 0.367 and 0.247 respectively. Width and recess length remain above 0.05 for all nonnegative correlations. The reported volume proxy, a product of three dimensions, stays below 0.05 even at r = 1 (p = 0.0466). This last result is sensitive to the test assumptions and multiple comparisons. None of the six tests estimates protection.

## Could a larger cavity explain the thicker wall?

Fit a separate intercept for each sex with one common slope relating wall thickness to depth. The adjusted gap equals the wall gap minus that slope times the depth gap. Although the paper gives no within-sex slopes, the standard deviations limit how steep the slope could be.

With equal group sizes, the largest possible positive slope from these summaries is bounded by the sum of the two within-sex products of wall and depth SDs divided by the sum of the two depth variances. This follows by bounding each covariance by the product of its SDs. Using the most favourable slope for explaining away the gap gives the following sample bounds.

* On the right, at least 0.203 mm remains, or over 0.190 mm allowing half a printed step of rounding in every input.
* On the left, the lower bound is −0.183 mm. The means and SDs alone leave room for a zero adjusted gap.
* Adjusting for width alone leaves at least 0.34 mm on the right and 0.33 mm on the left before rounding allowances.

These are bounds on fitted sample contrasts. Sampling uncertainty still applies. The two sides have different depth gaps, which changes the bound even if the underlying anatomy works alike. There is no demonstrated side-specific adaptation here. Joint adjustment for size, curvature and other aspects of development could yield a different result.

## Implication for the history of the brow

The [fossil comparison](PNEUMA.md) shows that the same arch projection can accompany different sinus volumes. The [contact model](BACKING.md) shows how a forward rim can intercept a blow even with compliant support. This study adds a third constraint. A single measure of cavity size can leave systematic wall variation unexplained. In a skull reconstruction, vary the thickness map and the position of internal supports while holding the outline fixed, then check whether the advantage persists across [different loading conditions](BROW_CT.md).

A thicker wall could accompany general growth, local reinforcement or both. Nothing in these summaries measures impacts, swimming, fighting frequency or the [institutions that might change exposure](SHORESTATUS.md). The observations come from one selected modern sample. They cannot establish the history of a population from the shape of a brow.

## Reproduction

Run `sh replay_sinuswall.sh` here with curl, uv and Lean 4.36.0. The [replay](replay_sinuswall.sh) verifies a PDF digest, extracts Table 2, checks Table 3's wall row, compares [results](sinuswall.txt), runs [tests](test_sinuswall.py) and checks [Lean](SinusWall.lean). The [calculation](sinuswall.py) uses published aggregate statistics. Lean verifies the numerical slope inequalities given the covariance bounds. No individual scans were obtained for this analysis.
