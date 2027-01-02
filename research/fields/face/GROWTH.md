# When does a projecting brow take shape?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20development). An independent reading of Figure 3 and clarification of the pooling rules would be particularly helpful.

[Would a younger hunting party leave heavier brows?](ADULTS.md)

[Which brother grows stronger?](GRIP.md)

Imagine two children growing up in the same fishing settlement. One learns to handle boats through relatives and eventually wins standing by organising crews. The other gains standing in public fights. Both may have shared food, childhood work and relatives for years before those paths diverged. And if size helps decide who gets encouraged to fight, their faces could already differ when the first bout begins.

That last possibility changes how we read a skeleton. Even a genuine advantage in a [blunt impact](APERTURE.md) could have arisen generations before its owner was born. A history of selection for protection, recruitment of already robust adolescents into contests and changes following repeated contact could all produce an association in adults. They put the difference at different points in a life.

## The centre and sides have different histories

[Shaping the human face](https://doi.org/10.1002/ar.25689) compares remains from southern Africa, western Europe and Greenland. The authors describe the centre between the eyebrows moving forward while the arches above the eyes initially move back. Between the second and third permanent molar stages the arches turn forward and down. This is a reconstruction from different people at successive dental stages. The late shape contrast alone is uncertain (brow, Table 6, p = .468).

The study also maps where the bone surface shows removal of tissue. The fraction of surface affected says little on its own about how fast bone forms elsewhere. A brow can project farther even as more surface shows resorption.

| Dental stage | Brows examined | Median resorbing surface | Cheekbone median |
|---|---:|---:|---:|
| Before eruption | 5 | 16.5% | 25.6% |
| Developing baby teeth | 15 | 12.4% | 19.8% |
| First permanent molar | 13 | 7.1% | 16.2% |
| Second permanent molar | 4 | 10.6% | 5.3% |
| Third permanent molar | 9 | 18.5% | 7.8% |

[Tables 1 and 4, Figures 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12803535/). Cheekbone sample sizes differ. The brow already shows extensive formation by the first permanent molar stage. Its shape and surface measurements come from partly different samples. The reported association between shape and surface pattern is imprecise (Table 7, R = .75, p = .167).

## How far does the pooled result travel?

The first-molar sample splits 3, 4, 6 across the three regions in the order above. Adults split 4, 3, 2. Pooling thus changes who contributes most. Three readings progressively add information.

1. **Tables alone.** Two synthetic assignments preserve all five stage distributions between assignments, reproduce the five published medians and give a pooled mean of 15.1% and sample SD of 11.3. In one, mean resorbing area falls in every region from first molar to adult. In the other it rises in every region. These examples deliberately test the tables alone. The plotted ranges rule them out.
2. **Add one whisker.** In [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12803535.1/AR-309-271-g002.jpg) the first-molar maximum appears below 17%, with no higher outlier. At least five adults reach the adult median, about 18.5%. Even the largest regional sample has only four adults. So at least two regions contribute adults above every first-molar observation. At least one region has a strict majority above them, since without a majority the three regions could supply at most 2 + 1 + 1. We cannot name that region.
3. **Add the boxes.** Give the three regions equal weight and ask how low the average of their adult minus first-molar mean differences could go. Assign the smallest adult values to the smallest adult samples, where each carries the most weight. Give the largest childhood values the greatest weight in the other direction. With approximate ranges and medians the lower bound is −1.41 percentage points. Adding approximate quartiles raises the bound to **+3.32 points**. This conditional bound concerns these samples. It neither requires a rise everywhere nor estimates a population effect.

For replication, read the upper left panel with 0% at about pixel row 276 and 80% at 44. Assume ordinary whiskers ending at observations and quartiles at ranks 4 and 10 of 13, 3 and 7 of 9. Use first-molar upper limits of 1, 7.2, 11 and 17% at ranks 4, 7, 10 and 13. Adult lower limits are 6, 8, 18.4, 22 and 28% at ranks 1, 3, 5, 7 and 9. These are manual allowances, not confidence limits. The majority argument needs no quartile convention.

## Two checks still open

The figure and table may use different pooling rules. If the same 46 equally weighted observations underlie both, the plotted extremes are difficult to reconcile with the printed SD. Read one observation at least 35% in stage 1, two at least 80% and 45% respectively in stage 2, and one at least 28% in stage 5. Seven stage 3 values are at most 7.2%. With a mean between 15.05 and 15.15 these eleven values alone require at least 6,087 squared percentage points of deviation. Even a population SD of 11.35 allows only 5,926 across all 46. Excluding the high outlier or using different weights would change the calculation. I would leave the pooled dispersion out of estimates of biological variation pending clarification.

Separately, in [supplementary Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12803535.1/AR-309-271-s002.docx) the shape sample age cells sum to 12, 16, 7 for the mid/upper face and 15, 8, 15 for the lower face. Printed totals are 12, 12, 7 and 14, 6, 15. The age cells agree with main Table 2 in every column. The brow surface counts used above agree throughout supplementary Table 1 and main Table 1.

## What to carry back to a lost shoreline

A settlement could replace lethal feuds with arbitration and still reward [public contests](CONTESTS.md). It could also restrict fighting to a few specialists while most adolescents gain standing through knowledge of routes and partners. The distribution of [repeated contact](SPARRING.md) across families and ages could then change even if the total number of fights stayed constant. A general label like coastal or complex would miss that change.

The most informative comparison would follow centre and arch projection separately before recruitment, through adolescence and after exposure. Include relatives who took different roles, timing of maturation, diet, dental development and injuries outside contests. Early differences could reflect shared development or recruitment. Divergence after recruitment would still need comparison with maturation and changes in work. This study lacks those histories and often lacks known sex. It gives no basis for assigning a fighting tradition, swimming adaptation or politics to a region from its brows.

Run `sh research/fields/face/replay_growth.sh` from the repository root with Python 3.10+, curl, sha256sum and Lean 4.36.0. [Replay](replay_growth.sh) pins all three sources. [Analysis](growth.py) reads the tables and uses the manual bounds above. [Tests](test_growth.py) check the synthetic examples and compare the sorting rule against exhaustive permutations. [Output](growth.txt) and [Lean](Growth.lean) cover the numerical results and the two conditional arithmetic checks respectively. Lean cannot verify the graph readings or the historical account.

[What does one facial maturity score miss?](FACETEMPO.md) compares five regions across three age bands.
