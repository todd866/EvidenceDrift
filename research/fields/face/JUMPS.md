# Can time on land change the skeleton of a swimmer?

> **Working note · open for review.** AI-assisted reanalysis of published trial summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Swimming%20and%20leg%20mineral). A check against the original training logs would help resolve the totals below.

[What did a later MRI study find for the diving markers?](BAJAU.md)

**Among adolescent swimmers, those assigned extra jumping gained an estimated 46 g more leg bone mineral over nine months.** Both groups kept swimming. That makes land activity a plausible source of skeletal differences even among people who spend substantial time in the water.

Consider two coastal settlements living off the same fishing ground. In one, adolescents haul gear across steep ground. In the other, older crew members land the catch close to home. Their leg bones could develop differently without any change in inherited buoyancy or in seafood consumption. This is a possible mechanism. The trial tested jumping, and its numerical effect cannot be assigned to hauling.

## What the experiment separates

The [PRO-BONE trial](https://doi.org/10.1007/s11657-018-0543-4) assigned additional jumping within three groups of adolescent boys. They had already chosen their sports. [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6244891.1/11657_2018_543_Fig1_HTML.jpg) shows 104 randomised and 93 analysed, including 37 of 39 swimmers. The abstract describes 93 as randomised. I used the flow diagram for allocation and Table 3 for the analysis.

The figures below are **adjusted gains in bone mineral content**, in grams. The paper adjusted for baseline bone measures, change in lean mass and maturity at follow-up. Those last two measures were recorded after assignment. Conditioning on them and analysing completers can change the causal interpretation.

| Sport | Jump and usual sport, legs | Usual sport, legs | Leg difference | Arm difference | Whole body excluding head, difference |
|---|---:|---:|---:|---:|---:|
| Swimming | 141 | 95 | +46 | +4 | +71 |
| Football | 150 | 131 | +19 | −2 | +61 |
| Cycling | 148 | 87 | +61 | +9 | +138 |

The paper reports a significant leg difference in swimmers and cyclists. For its main DXA measure, whole body excluding head, only cyclists met that criterion. A large gain during adolescence also occurred in the comparison arms. The intervention difference is the relevant quantity. The table gives no skull measurements, no total wet bone mass and no estimate of [swimming cost](TRIM.md).

## How secure is the leg contrast?

For swimmers, [Table 3, PDF page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC6244891.1/PMC6244891.1.pdf#page=7) gives 95% intervals of 124–159 and 77–114 g. With rounding, the gain difference is at least 45 g. The two half widths can sum to at most 37 g. For ordinary symmetric intervals using the same critical value, the standard error of a difference cannot exceed the sum of its component standard errors, whatever their correlation. Even this conservative lower endpoint is **at least 8 g above zero**. This calculation uses the conditional model in the paper. It does not repair attrition or covariate adjustment.

For a separate attrition check, hold the adjusted means fixed and give the one missing swimmer in each arm equal and opposite departures from their arm means. The gap vanishes at 46 divided by (1/20 + 1/19), about 448 g per missing swimmer. This is an arithmetic sensitivity scenario. Refitting the adjustment model could also change other estimates.

## Did swimmers respond more than footballers?

The leg differences are 27 g apart. A significant result in swimmers and an inconclusive one in footballers can occur even if both sports have the same underlying response. The paper explicitly designed its comparison within sports. I checked how strongly these summaries could support an additional comparison across sports.

Assume independent sports and ordinary equal-variance linear models within sports, with two group intercepts and three shared slopes. Evaluate adjusted means at the pooled covariate mean for each sport. The two groups' offsets from that mean point in opposite directions, so shared slope uncertainty gives nonpositive covariance between the adjusted means. Ignoring that covariance gives the smallest possible standard error for their difference under these assumptions.

Using the narrowest interval widths allowed by rounding and t critical values with 32 and 25 residual degrees of freedom gives minimum standard errors of 12.15 and 13.22 g. Even allowing 29 g for the difference between sports, the standardised contrast is at most **1.62**. The aggregate data give little leverage for claiming a special response in swimmers under this model. Other covariance structures or adjustment conventions require the original output.

## Which numbers need checking?

* **Training totals.** [Table 1, PDF page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC6244891.1/PMC6244891.1.pdf#page=5) gives three phase means summing to 5,873 jumps in swimmers, against 5,858 overall. If the same people contribute with equal weights, rounding to whole jumps permits a discrepancy of at most two.
* **Variation in dose.** The standard deviation of a sum cannot exceed the sum of the standard deviations for the same people. The swimmer total is 1,051 against a maximum of 204 + 434 + 298 = 936 before rounding. Football gives 1,281 against 155 + 444 + 434 = 1,033. Neither gap fits rounding. Cyclists pass both checks. Changing phase membership or using different estimators could break the identities. I would avoid calculating a benefit per jump from this table.
* **Percentage changes.** Subtracting each arm's adjusted gain divided by its own baseline reproduces the swimmers' leg result of about 5.6 percentage points. For footballers' arms this calculation stays negative under rounding (−1.23 to −0.17 points), whereas [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6244891.1/11657_2018_543_Fig2_HTML.jpg) shows a positive bar near two. The paper does not spell out the denominator. A separate model of individual percentage changes could give a different result.
* **Ultrasound.** The football intervention stiffness gain of 15.3 has printed limits 11.6 to 8.9. I excluded this interval from the margin calculation. It has no role in the leg mineral comparison.

## Implication for coastal history

For the [light skeleton hypothesis](WATER.md), keep three histories in play. Inherited changes might reduce mass. Young people might experience less land loading as boats replace overland journeys. A maritime economy might also increase local loading through work on shore. The second and third processes could coexist among families in the same community. [Adult divers](DIVERS.md) give a separate comparison later in life. None of these data establish that the brow followed the legs.

## Reproduction

[The effect of a high-impact jumping intervention on bone mass, bone stiffness and fitness parameters in adolescent athletes](https://pmc.ncbi.nlm.nih.gov/articles/PMC6244891/), *Archives of Osteoporosis* (2018), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate calculations. [Python](jumps.py) checks hashes and verifies the extracted table cells against the PDF. Figure 1 counts are transcribed and Figure 2 was read visually. [Output](jumps.txt) · [Tests](test_jumps.py) · [Lean](Jumps.lean). Lean checks the rounding contradictions and swimmer margin conditional on the supplied bounds. The statistical assumptions and source readings are separate.

```sh
uv run --with pymupdf==1.28.2 --with scipy==1.18.1 python jumps.py > /tmp/jumps.out
diff -u jumps.txt /tmp/jumps.out
uv run --with pymupdf==1.28.2 --with scipy==1.18.1 python -m unittest test_jumps
lean +leanprover/lean4:v4.36.0 Jumps.lean
```
