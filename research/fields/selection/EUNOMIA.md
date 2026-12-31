# Can a service infer that patients changed their minds?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FEUNOMIA.md). Please use public evidence only.

[Priebe et al.](https://doi.org/10.1192/bjp.bp.109.068916) asked whether an involuntary admission seemed right in retrospect. This differs from asking whether it felt coercive. A person can endorse the eventual outcome and object to the process. The paper used continuous ratings in its regression. This check concerns the descriptive tables and their use in governance.

Across 11 European site groups, 4,651 people were eligible and 2,326 enrolled. At one month 1,732 rated the admission and 55% scored above the midpoint. At three months 1,497 rated it and 63% scored above. The midpoint itself is neutral and falls in the table's “Wrong” complement. The printed one-month distribution on p. 180 totals 90% across 11 integer percentages. Ordinary rounding can lose at most 5.5 points. I checked the PDF visually and did not impute a correction.

[Enumeration](eunomia.py) uses Tables 1 and 3 independently of that distribution. It permits every integer count rounding to the printed percentages, including half ties, and enforces the published pooled percentages. The absolute number above midpoint was 950–961 at month one and 943–950 at month three. The proportion rose while the count could only remain equal or fall.

Within each site, the fewest observed switches into approval are the excess, if positive, of earlier nonapprovers plus later approvers over enrolment. People without ratings can occupy the remaining slots. Applied across sites this forces only **one** observed upward switch (Poland), and zero downward switches. These are separate minimum bounds, not estimates. More linkage information or additional constraints could tighten them.

## How many three-month orderings are guaranteed?

| Target population | Strict orderings preserved out of 55 |
|---|---:|
| Those who rated the admission | 54 |
| Those interviewed, including missing ratings | 35 |
| All enrolled | 2 |
| All eligible | 0 |

For each target, unobserved binary answers can vary freely in opposite directions by site. The results omit sampling uncertainty and assume a meaningful hypothetical response is possible. For enrolment, only the Italian sites above the Bulgarian and Polish sites survive. The Italian versus Swedish respondent rates of 86% and 46% become possible enrolment ranges of 68.2–89.1% and 25.8–70.1%. These are bounds on recorded answers under extreme selection, not estimates of a national trait. Even a preserved ordering requires [independent calibration](PRESSURE.md) to support an interpretation about underlying experience. The authors themselves discuss limitations of recruitment and local representativeness.

[Decision implications](DECISION.md)
