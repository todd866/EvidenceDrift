# Does a projecting brow come with a square chin?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregate results. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=CANDELA%20brow%20and%20chin). Independent replication of the brow rating with separate measurements of bone and soft tissue would help most.

A person could have a prominent brow, a square chin and little forward projection of the chin. If those features routinely developed together, an account of selection for protection would have to explain what happened to the whole combination. In a large photographic study they travel together only weakly. **The closest companion of a prominent brow was a sloping forehead.**

[Adhikari and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4874031/) rated photographs of 6,275 adults aged 18–45 in Brazil, Chile, Colombia, Mexico and Peru. Genetic analyses retained 5,958 after quality checks. Brow and cheek prominence each had three grades. Chin shape ran from pointed through round to square. Forward projection was rated separately. A square chin on this scale tells us little about the width or angle of the jaw farther back.

## What changes when the sample composition changes?

I used [supplementary Tables 2–5](https://pmc-oa-opendata.s3.amazonaws.com/PMC4874031.1/ncomms11616-s1.pdf#page=33) to calculate correlations after removing the linear association of each rating with recorded sex. This centres each score within sex and pools the residuals. It does not tell us that the two sexes have the same correlations.

| Pair of ratings | Published correlation | After accounting for sex |
|---|---:|---:|
| Brow and forehead slope | .57 | .402 |
| Brow and cheek prominence | −.10 | .064 |
| Brow and chin squareness | .08 | .039 |
| Brow and chin projection | −.01 | .051 |
| Chin squareness and projection | .04 | .047 |

The cheek result is instructive. The two ratings correlate with recorded sex in opposite directions, −.62 and +.24. Their product is −.149. Removing that contribution from −.10 leaves a small positive covariance. Allowing each printed correlation to move by .005 gives a partial correlation between .051 and .077, rounded outwards. This covers rounding alone. The brow's inter-rater agreement was .69 on the study's intraclass correlation scale. Shared viewing angle and grading could also contribute to the brow–forehead association.

[Table 14](https://pmc-oa-opendata.s3.amazonaws.com/PMC4874031.1/ncomms11616-s1.pdf#page=47) permits another sensitivity check. Suppose the same participants contributed to both tables and the covariate regressions are nested ordinary least squares fits. The extra fitted variation beyond sex is at most .3981 − .62² for brow and .0875 − .24² for cheek at the printed values. The absolute covariance removed by the extra predictors cannot exceed the square root of the product of those two amounts. Dividing the remaining covariance by the residual standard deviations gives a possible correlation of .038 to .094. This calculation uses printed values as exact. I could not verify identical analysis rows across tables. It is a conditional bound, not a fitted multivariable result.

## Where the genetic evidence reaches

The estimated additive heritability of the brow rating was **.44 with standard error .06** under the authors' genetic relatedness model controlling for age, sex and body mass index. That estimate concerns variation among these participants. The reported correlations of the rating with the three broad ancestry proportions were −.01, .02 and −.02. These proportions sum to one. The three numbers do not provide independent tests or a measure of variation across all populations.

The seven lead markers in Table 14 together added **0.46 percentage points** of explained brow variation beyond age, sex, body mass index and five genetic principal components. That is about 0.76% of the remaining variation in this sample. The largest separate increments were 0.24 points for rs1852985 near SUPT3H/RUNX2 and 0.22 for rs12644248 near DCHS2. Both were selected for nose associations. The increments overlap. The seven were never designed to capture all inherited variation in the brow.

One separate lead deserves a closer look. [Table 15A](https://pmc-oa-opendata.s3.amazonaws.com/PMC4874031.1/ncomms11616-s1.pdf#page=49) screened 15 markers previously linked to cleft lip or palate. For **rs2235371 in IRF6**, the strongest ordinal association was brow protrusion. The reported p value was .0019 and the authors' adjustment across 14 traits gave .0269. Treating all 15 markers as a further family gives a conservative Bonferroni value of .4035. The combined 15-marker test for brow went from a nominal .000000991 to .079 in the authors' simulations accounting for reuse of the sample to fit the score. That is a different test.

The paper's 501-person follow-up tested four nose associations. It did not retest IRF6 for the brow. A [later report, page 10 of the PDF](https://www.ojp.gov/pdffiles1/nij/grants/311660.pdf#page=10) cites this same association back to Adhikari and colleagues. I would keep IRF6 on the candidate list with replication unresolved.

## What this changes for the historical account

A community could reward conspicuous facial traits in public contests while the protective value of the underlying bone depended on eye position and the direction of contact. The two processes could favour different features. I would track [central and lateral brow development](GROWTH.md), [socket geometry](APERTURE.md), chin shape and forward projection separately. A single scale from gracile to combative would discard much of the variation here.

Weak correlations in living adults cannot rule out selection on combinations in the past. They also cannot establish that any visible trait signals a person's exposure to violence, a group's politics or its maritime history. The data concern surface ratings. Even a replicated genetic effect on a photograph would still need a link to bone geometry and protection.

Run `sh research/fields/face/replay_candela.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_candela.sh) checks two source hashes. [Code](candela.py) reads the published tables, [output](candela.txt) gives the calculations and [tests](test_candela.py) check the bounds. [Lean](Candela.lean) checks the conditional numerator sign and threshold arithmetic. No individual genotypes or photographs are used in this reanalysis.
