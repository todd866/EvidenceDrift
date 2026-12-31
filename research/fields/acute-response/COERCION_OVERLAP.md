# How many patients reported coercion and relief together?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOERCION_OVERLAP.md). Please use public evidence only.

In [KwaZulu-Natal, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10027751/), 131 involuntarily admitted adults were interviewed at discharge. The authors publish separate totals by insight classification. They allow a bound on experiences within the same respondents.

| Insight stratum | n | High coercion | High negative pressure | Relieved | Coercion and relief | All three |
|---|---:|---:|---:|---:|---:|---:|
| Lower |48|38|37|19|9–19|0–19|
| Higher |83|58|73|57|32–57|22–57|
| Total |131|96|110|76|41–76|22–76|

Each person can contribute at most twice to three totals unless they endorse all three. The higher stratum alone has 188 endorsements among 83 people, forcing 22 triple positives. Ignoring the strata gives only 20. For any given overlap j of coercion and relief, the pressure group of size y can overlap it by anywhere from max(0,j+y−n) to min(j,y). [Python](coercion_overlap.py) enumerates these bounds and checks the table against archived XML. [Lean](CoercionOverlap.lean) verifies the lower bounds for any eight-cell table. Only affirmative relief responses count. Uncertain responses are outside that set.

The Results also report 81 participants saying the stay was necessary. At least 46 of those 81 must be among the 96 scoring high on coercion. None of these calculations identifies individual responses, implies that emotions occurred at the same instant, or establishes that coercion helped. A person can value admission while objecting to how it happened. An AI record that makes relief or perceived necessity cancel coercion would erase documented overlap.

## What travelled from Karachi?

The [South African discussion](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2023.1113821/full) compares its 73% with 21% in Pakistan and 84% with 41%. Both Pakistani numbers concern the **involuntary subgroup** of [Zuberi et al.](KARACHI_COERCION.md), matching the South African admission category. The disputed overall 70% did not enter these two comparisons. The discussion mentions mixed recruitment and threshold differences. Mixed recruitment alone cannot explain the 21% because the 53 voluntary patients are outside that denominator.

Karachi's high coercion threshold was 2 and high negative pressure was above 2.07, hence at least 3 for integer scores. KwaZulu-Natal used 3 and 4 respectively. Raising the Karachi cutoffs could only lower or preserve its fractions. This does not establish a country effect. Karachi used Urdu within 24 hours, while the South African study used English at discharge with isiZulu clarification available. The latter acknowledges a lack of local short-form validation. The [2025 scoping review](https://www.mdpi.com/2227-9032/13/15/1868) lists the Karachi study as reference 93. Inclusion does not independently validate the scores.

## A denominator recovered in Europe

[EUNOMIA Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC3227658.1/pone.0028191.g001.jpg) supplies the denominator absent from the selected follow-up cohort. Among 5,004 screened voluntary patients, 1,070 (21.38%) met the threshold of 3. Of these, 260 refused baseline and 46 were lost for organisational reasons, leaving 764. This European 21% concerns **voluntary** admissions. The same rounded number in Karachi concerns involuntary admissions.

Of 2,326 screened involuntary patients, 50 lacked scores. This explains why the [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3227658/) three group headers sum to 3,040 while the full sample is 3,090. The high fraction is 2,051/2,276 (90.11%) with scores or 2,051/2,326 (88.18%) counting all screened in the denominator.

Treating every eligible person without a score as unknown gives worst-case ranges of 13.26–51.26% voluntary and 44.10–95.16% involuntary. These are logical extremes across the eligible frame, not confidence intervals. Even if every unmeasured involuntary case scored low, reversing the observed ordering would require at least 2,490 of 3,067 unscreened voluntary cases to score high. The study describes random sampling of voluntary admissions in four countries. The extreme assignment ignores this design and is not a probability estimate.

[How did the same patients revise their views?](REVISION_PAIRS.md)
