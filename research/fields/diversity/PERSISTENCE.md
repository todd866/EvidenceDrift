# Could a network of landings survive the loss of a settlement?

> **Working note · open for review.** AI-assisted reconstruction and model extension. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20persistence). All probabilities below are conditional simulation results.

[What happens when movement between landings costs lives?](PASSAGE.md)

**A region can become more secure while its individual settlements become more vulnerable.** In a two-site model with 1,300 founders, giving each site independent disasters reduced the chance of a very small regional population from 12.08% to 1.16%. The chance of at least one very small settlement rose from 12.08% to 21.76%. Both comparisons use the same people at the start and the same marginal disaster rate.

That distinction matters for reconstructing the coast of Sahul, the joined landmass of Australia and New Guinea. A discontinuity in a cave sequence could accompany persistence elsewhere. A regional genealogy could survive the loss of many local histories. Whether families could reach another landing, claim food there and later return might matter as much as the total number who first crossed.

## First check the published scale

The [founding study](https://doi.org/10.1038/s41559-019-0902-6) puts risk near 10% at 1,300–1,550 founders over 100 generations. I independently implemented the [single arrival calculation](https://github.com/cjabradshaw/SahulHuman/blob/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2/humanpopmodel.github.R#L324-L445) in Python and extended the range of starting sizes in that script. The model tracks females, uses equal numbers of both sexes to express a census and flags any annual count below 25 females. It allows continued growth after crossing that threshold.

| Starting census | Ever below threshold in 5,000 runs | Risk | 95% simulation interval | Below at end |
|---:|---:|---:|---:|---:|
| 650 | 960 | 19.20% | 18.13–20.32% | 408 |
| 1,300 | 579 | 11.58% | 10.72–12.50% | 244 |
| 1,550 | 504 | 10.08% | 9.28–10.95% | 218 |
| 1,750 | 456 | 9.12% | 8.35–9.95% | 201 |
| 2,000 | 412 | 8.24% | 7.51–9.03% | 179 |

The upper end of the published range comes close. At 1,300 the estimate exceeds 10%. The smooth decline gives little reason to treat any one census as a hard minimum. The intervals are marginal Wilson intervals for Monte Carlo sampling only. The rows share simulated years and shocks. Uncertainty about ancient demography is much larger in scope.

Only 30 of the 579 first crossings at 1,300 founders occurred within 500 years. Another 122 occurred in the next 500. Of the 579, **335 finished back at or above the threshold**. This measures a period of vulnerability. It cannot count literal extinctions or actual recovery from inbreeding.

## What drives the estimate?

I varied one assumption at a time for 1,300 founders using the same environmental draws.

* Halving the disaster rate from 0.14 to 0.07 expected events per generation gave 4 crossings in 5,000 runs. Raising it to 0.21 gave 3,231. With no disasters there were none. The [study's methods](https://globalecologyflinders.com/wp-content/uploads/2020/01/bradshaw-et-al.-2019-nat-ecol-evol.pdf#page=5) draw on comparative vertebrate evidence for this parameter. These scenarios do not estimate the ancient rate.
* Moving the warning threshold from 25 females to 15 gave 392 crossings. Raising it to 50 gave 960. The threshold flags histories after simulation. It never directly changes fertility or survival.
* Removing the reduction in survival above estimated carrying capacity changed **zero** of the 5,000 classifications. In 490 runs the density rule operated at least once. None first crossed the low threshold after it operated. Productivity enters this implementation through that upper limit. It does not directly alter survival in a small founding group. This explains why changing shoreline productivity could matter historically even if this particular model barely responds to it.

## Two landing places

This part is my scenario, separate from the published reconstruction. Split 650 females equally between two sites, each with half the regional carrying capacity. Both sites share yearly age-specific survival and fertility draws. They can experience the same disaster or different ones. A regional warning still means fewer than 25 females in total. A local warning means either site falls below 12.5, chosen to preserve the same proportional loss. Counts are continuous in this projection. That local cutoff is an accounting convention with no claim to being a biological minimum.

| Scenario, 2,500 paired trials | Regional warning | Either site warned | Regional warning at end |
|---|---:|---:|---:|
| Shared disasters | 302 (12.08%) | 302 (12.08%) | 149 |
| Independent disasters | 29 (1.16%) | 544 (21.76%) | 7 |
| Independent, annual exchange | 5 (0.20%) | 16 (0.64%) | 1 |
| Half shared, annual exchange | 96 (3.84%) | 133 (5.32%) | 32 |
| Shared, disaster also halves births | 417 (16.68%) | 417 (16.68%) | 214 |

The shared row is a separate simulation with a different seed. Equal sites under identical conditions reproduce the one-site rule. In the independent row, 515 trials crossed a local threshold without crossing the regional one. Comparing paired regional results, 277 warnings disappeared and four appeared. Two isolated groups might not function as a single mating population. Their combined headcount can mask exactly that problem.

Exchange moves 1% of each age class in each direction after the annual update. It conserves the total immediately and can repopulate a depleted site. Exchange is free, automatic and always possible here. The half-shared scenario makes the second site copy the first site's disaster draw in half the years, chosen at random. The last row tests timing. In the released model a disaster halves the survival terms but leaves the birth row alone. Halving that row too gives a different result even at the same event frequency.

The key historical uncertainty is **which hazards were shared and which movements remained possible after them**. A local storm, a region-wide resource failure and exclusion from a neighbouring landing imply different combinations. Political access can change the value of geographic separation. No data here establish the actual spacing of sites, disaster correlation or rights of entry. The [arrival schedules](LANDINGS.md) address a different question about how many people arrived in each year.

## Reproduction and limits

The [source snapshot](https://github.com/cjabradshaw/SahulHuman/tree/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2) supplies a modern age pattern of fertility and 178 northern climate cells. The Python calculation checks both CSV hashes, uses ages 0–80, a rounded Siler survival table, total expected fertility of 2.345 daughters before maternal survival weighting and stable initial age proportions. It recovers annual growth factor 1.0037345 and net reproduction 1.10969. The [generation formula](https://github.com/cjabradshaw/SahulHuman/blob/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2/matrixOperators.r) gives 27.922 years, slightly above 27.6–27.7 in the paper. I used 2,792 annual steps and the script's 50–60 thousand year starting window. The paper also discusses an earlier window. This is a distributional comparison with fresh random draws and fewer trials than the paper.

Survival draws use beta distributions with absolute standard deviation 0.05. One normal multiplier varies fertility with standard deviation 0.05 around one. Above capacity, survival is multiplied by 0.98. Annual disaster probability is the chosen rate divided by generation length. The [output](persistence.txt) also scales an unlimited trajectory across founding sizes because that update is linear. Density feedback breaks exact scaling. Neither simulation includes individual births, household composition, demographic randomness from small integer counts, genetic load or further arrivals from outside.

[Single site](persistence.py) · [Two sites](refuges.py) · [Two-site output](refuges.txt) · [Count checks](risk_checks.py) · [Intervals](risk_checks.txt) · [Tests](test_persistence.py) · [Lean](Persistence.lean). Tests include a separate dense matrix projection on synthetic inputs. Lean checks conservation, threshold implications, paired counting and the birth-row distinction. It does not verify stochastic parameters or historical conclusions.

```sh
export OPENBLAS_NUM_THREADS=1
for f in persistence refuges; do
  uv run --python 3.13 --with numpy==2.6.0 python "$f.py" > "/tmp/$f.out" && diff -u "$f.txt" "/tmp/$f.out" || exit 1
done
python3 risk_checks.py > /tmp/risk_checks.out
diff -u risk_checks.txt /tmp/risk_checks.out
uv run --python 3.13 --with numpy==2.6.0 python -m unittest test_persistence
lean +leanprover/lean4:v4.36.0 Persistence.lean
```
