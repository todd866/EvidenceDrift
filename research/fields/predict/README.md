# Which patients should get an early medication change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fpredict%2FREADME.md). Please use public evidence only.

[PReDicT](https://pmc.ncbi.nlm.nih.gov/articles/PMC8134561/) randomized 913 people.
In the first two weeks clinicians changed treatment for 65% of predicted
nonresponders with feedback versus 20% under usual care. For predicted
responders the rates were 15% and 16%. These are descriptive rates.
The eight-week primary response odds ratio was 1.18 (95% CI 0.89–1.56).
All four depression intervals in Table 2 include one. That leaves benefit
and harm open. Table 3 reports favorable secondary findings for anxiety at
week 8 and functioning at week 24. The functional difference was inconclusive
at week 48. The initial algorithm was refined using 67 usual-care patients.
Table S1 reports a post-update primary OR of 1.06 (0.77–1.46).

## Two small figure errors

[Supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8134561.1/41386_2021_981_MOESM1_ESM.docx)
SHA256 47fd36ea924db71938f1130971fdc24c8041e52d58fed17c22312c1918c738eb.
Figure S4 by country, usual care only. Each pair gives actual nonresponders
then responders. Final columns count correct predictions. Always predicting
response is a fixed benchmark, with no country-specific tuning.

| Country | Flagged | Unflagged | Algorithm | Always response |
|---|---|---|---:|---:|
| France | 4, 7 | 8, 16 | 20 | 23 |
| Germany | 10, 10 | 14, 23 | 33 | 33 |
| Netherlands | 8, 1 | 8, 8 | 16 | 9 |
| Spain | 16, 10 | 20, 20 | 36 | 30 |
| UK | 32, 24 | 56, 77 | 109 | 101 |
| Total | 70, 52 | 106, 144 | 214 | 196 |

These sum to Figure S3. Its 57.53% is 214/372. Equal weighting of class
recalls gives (70/176 + 144/196)/2 = 56.62%. The same figure gives
sensitivity as 39.87%, whereas 70/176 rounds to 39.77%. The prose
reports ordinary accuracy and rounds sensitivity to 40%, both consistent. Small
country cells cannot establish differences between health systems.
The 372 scored controls are a subset of the 453 randomized controls.
No assumption of independent validation or representativeness is needed.

## What would actually justify targeting?

The flags concentrated failures, 70/122 versus 176/372 overall. Suppose
a clinic could offer 122 people a specific early change. Uniform random
allocation would reach 57.72 failures in expectation. Targeting reaches 70.
That is a real gain in finding failures, measured against usual care.

Now grant that this particular change never harms response and would turn
40 of the 176 failures into responses if offered universally. This is an
illustration with fixed outcomes and no interference. The trial tested
discretionary feedback, not this fixed action. Random allocation gains
13.12 responses in expectation. If 13 rescues lie inside the flags,
targeting loses. Move one rescue inside, holding all prediction counts
and the overall effect fixed, and targeting wins.

[Lean](Real.lean) also gives a sharp limit. For R total rescues, at least
max(0,R−106) must be flagged. This exceeds 122R/372 from 158 rescues
onward. At 157 both answers remain possible. This very high threshold
applies only when nothing else is known about rescue allocation under
the stated assumptions. It is not a required clinical effect size.

To resolve the decision, freeze the prediction before acting and randomize
the same change within both flag groups. Compare the two absolute response
gains, retaining adverse outcomes and function separately. The decision
depends on that difference even with perfect knowledge of average efficacy.
