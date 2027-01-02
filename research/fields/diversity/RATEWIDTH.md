# How precise is the reported peak in diabetes incidence?

> **Working reanalysis · open for review.** AI-assisted arithmetic audit, with an independent Gemini calculation of the log and exact thresholds. Published aggregates only. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

[Hare et al. (2022), Results, pp. 4–5](https://bmjopen.bmj.com/content/12/5/e059716) report 483 new diabetes diagnoses across all ages in remote Northern Territory communities. At ages 50–59 the rate was 16.4 per 1,000 person-years with a 95% interval of 15.9–16.9. **Even assigning all 483 diagnoses to this one band gives an interval at least 2.91 units wide under each of three ordinary Poisson calculations.** The printed width allows at most 1.10 after rounding.

## Can the same procedure reproduce the other intervals?

| Method | All ages, 7.9 (7.3–8.7), 483 events | Adults, 12.6 (11.5–13.8), example 450 events | Minimum events fitting ages 50–59 |
|---|---|---|---:|
| Symmetric Wald | No | Yes | 3,416 |
| Log scale | Yes | Yes | 3,414 |
| Equal-tail exact (Garwood) | Yes | Yes | 3,443 |

The adult example is a mathematical witness. The actual adult count is unnecessary for this check. Each row tests each interval separately. The last column diagnoses a mismatch under the model. It does not estimate how many people had diabetes.

For event count k and fixed exposure, multiply the underlying rate by 1 ± 1.96/√k, exp(±1.96/√k), or the 2.5% and 97.5% unit-scale gamma quantiles with respective shapes k and k+1 divided by k. Give the point and both endpoints ±0.05 rounding tolerance. Divide the endpoint ranges by their multipliers and require a common rate in all three ranges. Search every count from 1 through 6,000. For a hand check, the Wald half-width is at least 1.96 × 16.35 / √483 ≈ 1.46, exceeding 0.55.

## What remains open

The paper specifies a prevalence formula. I could not find a corresponding incidence interval method. A model borrowing information across ages, a different variance target or a reporting issue could change the interpretation. The subgroup counts, exposure and exact Stata command would resolve much of this ambiguity. The calculation does not invalidate the point estimates. In particular, ranking 16.4 above 15.6 at ages 40–49 gives little basis on its own for locating a biological transition. See the [age gradient analysis](LIFETEMPO.md).

Run `sh replay_ratewidth.sh` here with curl, sha256sum, uv and elan. [Replay](replay_ratewidth.sh) checks a pinned XML hash, [report](ratewidth.txt), [tests](test_ratewidth.py) and [Lean](RateWidth.lean). Lean verifies the squared integer Wald bound for all counts up to 483. [Python](ratewidth.py) extracts the printed rates and numerically checks all three methods.
