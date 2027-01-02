# Can more exchange mean fewer gatherings?

> **Working analysis · open for review.** Reanalysis of a food storage experiment and a separate model of visits to a shared landing.

Suppose a host can receive goods on one visit and release them on another. Different groups can then keep their own schedules. If people change plans only when an exchange fails, the incentive to meet in person weakens. In the example below allowing deliveries two slots early triples completed exchanges and cuts four-way gatherings by about four fifths. A coarse deposit containing material from every group can become **more** common even as actual meetings decline.

## What could people hold over?

[Blasco et al. (2019)](https://doi.org/10.1126/sciadv.aav9822) interpret marks at Qesem Cave in the Levant, dated broadly to 420–200 thousand years ago, in light of experiments processing deer bones after different delays. Their experiments bear on the physical feasibility of keeping a resource. They cannot establish that different communities exchanged it.

I extracted all 45 experimental observations from [supplementary Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6785254.1/aav9822_SM.pdf#page=7). I divided extracted marrow mass by bone mass without skin and tendons and multiplied by 100. All rows match the printed percentages to rounding. I then fitted a common starting value and a slope per treatment, following the equation in the [Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6785254/). The fitted starting value is 8.095%, matching 8.1% in print.

| Treatment per experimental methods | Printed common-intercept slope | Refit slope (OLS SE) | Separate fit slope |
|---|---:|---:|---:|
| SC1 outdoor autumn | −0.2 | −0.171 (0.158) | −0.308 |
| SC2 outdoor spring | −1.4 | −1.026 (0.254) | −0.877 |
| SC3 indoor | −1.0 | −1.432 (0.364) | −1.201 |

Slopes are percentage points per week. **The indoor and spring labels appear reversed in the common-intercept equation.** The separate fits recover the slopes and intercepts in [Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC6785254.1/aav9822-F4.jpg) under the methods labels. The indoor series ends at week four and includes the four skinless specimens. Excluding those four preserves the ordering. The conventional standard errors reported here assume independent equal-variance errors. They do not fully reproduce the printed uncertainties. These calculations cannot determine where the discrepancy arose.

The paper describes an individual upper value of 123 kcal. The two autumn week-two values average 123.14 kcal, with a maximum of 135.36. The table uses 9.4 kcal per gram of extracted marrow throughout. The methods give 9.4 per gram of fat and the text estimates 8.7 per gram of marrow. Different energy conventions could contribute to the discrepancy.

The broad seasonal contrast survives. The last two autumn bones still yield marrow at week nine. But among the ten autumn bones from week five onward, table energies range from 3.76 to 109.04 kcal. Different bones were opened each week. A weak average slope cannot guarantee the contents of a particular cache. This is neither a food safety study nor an estimate of a trading institution's reliability.

## What does a host change?

Use the [previous learning rule](GULFLEARN.md). Each round has eleven slots. A, B, C and D have speeds (1,4,2,3) and open widths (1,2,3,4). At A's sole opening, the other three groups each supply one item from their latest available slot up to L slots earlier. Each round is a fresh eleven-slot plan ending at A's opening. No delivery can serve two rounds. The host can hold three items. Nobody waits in person. The calculation assumes the groups know when to deliver and that A can settle all obligations.

If all items are available and survive, keep the plan. Otherwise move one random group's phase one step either way. After the decision reset every phase uniformly with probability 0.02. Slots have no assigned duration. The experimental slopes above supply **no parameters** to this exercise.

| Maximum wait | Loss per slot | Completed per 100 rounds | Exact gatherings | All four in one 11-slot bin |
|---|---|---:|---:|---:|
| 0 | none | 27.55 | 27.55 | 27.55 |
| 2 | none | 90.01 | 5.32 | 76.54 |
| 2 | 10% shared | 63.45 | 14.33 | 56.31 |
| 2 | 50% shared | 34.68 | 24.83 | 33.36 |
| 2 | 50% per item | 31.67 | 26.00 | 31.60 |
| 7 | none | 100.00 | 1.80 | 67.40 |

![Sensitivity to delivery risk and the width of the observation window](gulfstore.png)

A shared failure destroys the exchange if it occurs anywhere from the earliest deposit to pickup. Independent risk applies separately to each item during its wait. With risk h per slot the success factor is (1 − h) raised to the longest wait or the sum of waits respectively. All losses are independent across rounds. Permanent host disappearance, costs of guarding goods and strategic default could change the result.

**The decline in meetings depends on learning.** With fixed uniform independent plans, exact gatherings stay at 1.80% whatever the waiting allowance. Two slots of storage raise feasible exchanges from 24 to 420 of 1,331 relative plans. Once staggered delivery works, groups stop searching for simultaneous openings. At seven slots every plan works without loss.

For a completed exchange spanning d slots, the chance its deliveries fall in one bin of width b is max(0, 1 − d/b) under a uniform random boundary. This counts only visits belonging to that exchange. It assumes perfect preservation, recognition and linkage. Real deposits can combine unrelated rounds, while [loss of the landing itself](GULFTRACE.md) can erase the entire local record. Storage could leave additional material traces. Finding several origins in one deposit cannot by itself distinguish a gathering from a succession of deliveries.

## Reproduce

Run `sh replay_gulfstore.sh` here with uv, curl and elan. The script downloads the public supplement to temporary storage and verifies its SHA-256. [Extraction and regression](qesemstore.py) produce [these checks](qesemstore.txt). [Calendar code](gulfstore.py) solves for the stationary distribution in A's frame. Reset contracts probability differences by at least 2% per step, so an L1 step below 0.02 × 10⁻¹⁰ bounds the remaining error by 10⁻¹⁰. [Full results](gulfstore.txt) include four observation widths. [Tests](test_gulfstore.py) check the previous baseline, enumerate bin boundaries and compare a risky case against the full 14,641-state chain. [Lean](GulfStore.lean) checks finite opportunity counts, the bin arithmetic and the autumn pair's mean. It does not verify the statistical fit or archaeological interpretation.

[How well can a cut mark date a meal?](QESEMMARKS.md) checks Figure S2 and bounds how frequently individual bones could carry the experimental damage.

[Did several families use the same granary at Dhra’?](DHRASTORE.md) examines a surviving raised floor, the radiocarbon dates and the difference between concurrent storage and shared ownership.
