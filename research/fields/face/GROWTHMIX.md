# When more observations cannot distinguish two developmental histories

> **Working reanalysis · open for review.** AI-assisted, with Gemini input on the model design. Published school summaries and synthetic data only. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**Two simulated populations can have identical recorded age, height, combined growth score and facial shape for every child, yet differ in which component of growth tracks facial development.** We checked exact agreement through 65,536 synthetic records. Retaining weight separately distinguishes these examples. The underlying study collected weight, so this is a limit of a particular summary, not a claim that the original data cannot answer more.

## Why the history matters

Imagine two fishing settlements exposed to raids. In one, adults pool food and children take on guard duties early. A child might learn to recognise danger years before reaching physical maturity. In another, displacement interrupts meals and sleep. A child might assume adult responsibilities earlier while growing more slowly. A third possibility is that prolonged dependence on skilled adults makes delayed independence valuable despite danger. These histories can overlap within families. Responses may include learned behaviour, developmental plasticity and direct harm. Calling each one a strategy would assume a benefit that needs separate evidence.

The [evidence on threat and puberty](SAFETYTIME.md) makes timing worth examining. A [study of children aged 5–19 around Mwanza, Tanzania](https://pmc.ncbi.nlm.nih.gov/articles/PMC5770324/) goes further by measuring growth and three-dimensional facial shape in the same children. Cole and colleagues report that some aspects of facial shape in children with growth faltering resembled those of older children. They also report that school setting and local economy were perfectly correlated in their sample. That leaves a real historical question about which features of life varied together.

## What the public tables recover

The first principal component (PC1) of height, weight and head circumference z-scores captured 81% of their variation. Table 6 lists 1.4% of facial shape variation for this score and the text reports 8.4% for the whole model. These percentages have different denominators. The first describes a growth summary. The latter two describe shape.

We regressed the **published school means** of PC1 on mean height and weight z-scores, with an intercept, across 27 rows in Table 3. Then we added mean head circumference.

| Weighting | Height and weight R² | Added R² from head circumference | Partial correlation with head circumference | Range omitting one school |
|---|---:|---:|---:|---:|
| Equal schools | 97.15% | 0.74 percentage points | 0.508 | 0.377–0.587 |
| Listed school N | 95.71% | 1.06 percentage points | 0.497 | 0.392–0.623 |

A moderate correlation among the residuals can coexist with a small increase in total variance explained. These are associations among rounded school averages of a score and its own inputs. The listed counts sum to 6,560. The analysis samples vary across the paper. Neither column estimates an individual nutritional effect or reconstructs the authors' PCA weights. No school-level facial coordinates enter this regression.

## Two synthetic histories with the same reduced result

Use three standardised growth variables H, W and C for height, weight and head circumference. Set each pairwise correlation to 0.715. The first component is proportional to H + W + C and accounts for (1 + 2 × 0.715)/3 = 81%. This is one possible covariance matrix. We chose the correlation to match that percentage.

Construct a ten-coordinate shape outcome. In one history its first coordinate decreases with the part of C left after adjustment for H and W. In the other it decreases with the part of W left after adjustment for H and C. Both share the same age contribution, other controls and orthogonal noise. These coordinates are illustrative and carry no anatomical units.

After accounting for H, the score captures 1 / [2(1 + 0.715)] of the variance of either standardised unique component. We therefore assign that component 4.802% of shape variation, so the score adds 1.4 percentage points by construction. The remaining fitted terms contribute 7 points. These examples match two reported percentages. They do not reconstruct the original interaction terms, permutations, genetics or sample.

| Synthetic result | Head component | Weight component |
|---|---:|---:|
| Full reduced model R² | 8.4% | 8.4% |
| Score contribution after height and controls | 1.4 points | 1.4 points |
| Score contribution after also including weight | 4.802 points | 0.835 points |
| First coordinate association after also including weight | Negative | Positive |

**The stronger check keeps every reduced observation identical.** In a second run, exchange the weight and head circumference columns while retaining the outcome. The sum is unchanged for every row. The same outcome now tracks the other component. The program checks this at 128, 4,096 and 65,536 observations. This exchange is possible because the synthetic inputs are symmetric. Externally known component distributions or separate measurements could break it.

Any rule given only the identical records gives the same answer in both histories. With equal prior probabilities and a forced choice, its expected success is 50%. More observations of this kind cannot help. This is a question of identification. A study could have excellent power to detect the common association. Even a very small p-value for that association would leave the two histories tied. The [American Statistical Association statement](https://www.amstat.org/Asa/Files/pdfs/p-valuestatement.pdf) gives broader guidance on threshold-based conclusions.

## What would change the interpretation?

The authors already report a significant association in a separate analysis of genetic-model residuals including weight, age, height and facial size (Figure 8B). Both synthetic histories retain a nonzero association after weight adjustment. The informative comparison is the direction and magnitude of the multivariate coefficients with each component separated on the same records.

When the very same height and weight z-scores are held fixed, the remaining linear score variation is proportional to residual head circumference, assuming a nonzero loading. Raw height and weight, age transformations and interactions need not give that exact identity. Head circumference and facial shape are distinct measurements. The association could reflect coordinated growth, undernutrition, measurement patterns or several processes together. Variation left after fitting additive genetics does not uniquely measure environmental exposure.

To connect this to political organisation, collect independent histories of violent exposure, food interruptions, care and work responsibilities alongside repeated growth and facial measures. Which milestones shift together, which diverge and which recover after conditions improve would distinguish histories that a single maturity score merges. The Tanzanian analysis did not measure the proposed safety pathway.

## Reproduce

Run `sh replay_growthmix.sh` here with curl, sha256sum, uv and elan. [Replay](replay_growthmix.sh) verifies the source hash, [report](growthmix.txt), [five tests](test_growthmix.py) and [Lean](GrowthMix.lean). [Python](growthmix.py) extracts the school summaries and generates the synthetic comparisons. Lean checks integer versions of the coefficient substitution, sign contrast, calibration and equal-record decision count. It does not validate biological assumptions.

[Do children respond to better care on one timetable?](CARETIMING.md) compares three growth outcomes after random assignment.
