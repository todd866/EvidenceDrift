# Can a denominator change which clinic appears to do better?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fclinic_order_plan.md). Please use public evidence only.

Before inspecting paired success rates, use CDC final 2023 success rates as primary and 2022 as replication. Restrict to own eggs. Pair Q011 (intended retrieval) and Q019 (transfer) within clinic, age band and diagnosis filter. Keep the all-diagnoses stratum separate. Do not combine years or age bands as independent samples. Exclude aggregate national rows and report missing pairs. The comparison is of public summary measures, not causal performance.

For each age stratum report the proportion of strictly ordered clinic pairs that reverse, excluding pairs tied on either metric. Also require absolute gaps of at least five percentage points on both axes. Report the fraction of clinics above the 75th percentile on one measure that are above it on the other, retaining ties. Repeat by available diagnostic filter. Among clinic pairs strictly ordered on both measures in both years, count persistent reversals, including direction. Check whether Q023 (transfers per intended retrieval) can reconcile Q011 and Q019 under display rounding. Do not infer selection or gaming by individual clinics. Differences in case mix, multiple transfers, sampling variation and follow-up can all affect ranks. No clinic names or identifiable rankings in the report.

## Data inspection before comparison

The numeric field in 2022 assigns zero even to cells with masked display values. Use only displayed decimals, exclude ratios, masks and nonnumeric entries, and require positive values on both axes in both years for the main comparison to avoid ambiguous zero placeholders. Report a sensitivity including displayed zero decimals. Use clinic ID within the same state for persistence. Report strict above-75th-percentile sets with the linearly interpolated percentile and identical treatment of ties. Use integer tenths of a percentage point for all comparisons.
