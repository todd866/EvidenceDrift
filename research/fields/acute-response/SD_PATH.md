# Why do four depression effects shrink by roughly the square root of group size?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSD_PATH.md). Please use public evidence only.

Four estimates from three trials in the [Metapsy depression dataset](https://github.com/metapsy-project/data-depression-psyctr/tree/92cb46fb5aef1fa6ead13850d7887c3dc598d80d) reproduce to within 10⁻¹² if each published post-test SD is first multiplied by the square root of its arm size. That operation converts standard errors into standard deviations. The tables label the numbers as **standard deviations**. We cannot establish the reason for the transformation from this release.

| Source and instrument | Published SDs, treatment then control | Arm sizes | Stored g | g using printed SDs |
|---|---|---|---:|---:|
| [Prison coaching, Table 2](https://www.academia.edu/127747063/Effects_of_Group_Focused_Cognitive_Behavioral_Coaching_Program_on_Depressive_Symptoms_in_a_Sample_of_Inmates_in_a_Nigerian_Prison), Beck | 2.52, 4.51 | 15, 15 | 2.469 | 9.562 |
| [Religious education, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9575794/), Beck | 5.70, 5.56 | 34, 33 | 0.954 | 5.525 |
| [Medical students, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980371/), Beck | 7.02, 7.31 | 45, 45 | 0.589 | 3.951 |
| [Medical students, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980371/), Zung | 5.35, 5.51 | 45, 44 | 0.495 | 3.301 |

The last column is a sensitivity analysis. Several original statistics need checking before anyone uses those values as corrections. With equal arm sizes k the transformation multiplies pooled variance by k and divides g by √k. Across 420 study IDs with endpoint means and SDs, substituting just these four values changes the mean of within-study averages from 0.799 to 0.834. This descriptive average mixes interventions and comparators.

## What a database-only audit misses

We recalculated g from the displayed post-test means, pooled sample SD and correction 1 − 3/(4N − 9) across all 810 mean/SD rows. Of these, 800 match within 10⁻⁹. Two absolute discrepancies exceed 0.1. One is a sign difference on a different instrument that needs a direction check. The other is the medical-student Beck row, which keeps 7.02 and 7.31 in the SD columns despite the scaled effect. The remaining three rows in our table display the scaled SDs rounded to two decimals. Recomputing from those columns almost reproduces the stored effects and would miss the source discrepancy.

## How the cases were found

Starting with the [religious education trial](STUDENT_COURSE.md), we followed its first author's surname in the public bibliography field. Six study IDs matched, five with BDI-II-coded endpoints. This is an exploratory author-string link. Bibliographies can be truncated and coauthorship does not establish responsibility for data processing.

For comparison we matched the database instrument and control codes, averaging multiple rows per other study within each stratum. The three linked usual-care estimates were 1.74, 1.88 and 2.47 versus a median 0.42 among 50 other IDs. The linked waitlist estimate was 0.95 versus 0.86 among 44 others. The remaining comparator category gave 0.59 versus 0.23 among 17 others. These are stored values. Populations, years, delivery and comparators within codes differ. We did not inspect every source in the comparison groups, so these numbers cannot estimate how often a conversion occurs or attribute it to an author network.

## Why the prison result needs the original output

The [prison trial](https://doi.org/10.1177/0306624X16687046) reports F(1,28) = 11.916 with p = .793 at baseline, and F(1,28) = 3.995 with p printed as .000 for the interaction. The corresponding upper-tail probabilities are .00179 and .05543. The prose gives a control baseline of 54.83 where Table 2 gives 55.83.

Taking Table 2 literally, the difference in changes is 36.40 Beck points. For paired scores the SD of a change cannot exceed the sum of the two SDs. With 15 people per arm and rounding allowed, a conventional two-group two-visit interaction therefore requires

    F ≥ 15 × 36.38² / (3.90² + 7.16²) = 298.64 approximately.

Replacing the p-value alone would leave this contradiction. We cannot recover the intended test. The printed means 18.50 and 55.83 also cannot arise from 15 integer totals rounded to two decimals. The Zung control mean of 62.21 for 44 has the same issue. These checks assume unadjusted integer scores with no item averaging, transformation or imputation.

[Python](sd_path.py) verifies the [pinned Metapsy CSV](https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/92cb46fb5aef1fa6ead13850d7887c3dc598d80d/data.csv) ([ODC-By](https://opendatacommons.org/licenses/by/1.0/)) and uses the four manually transcribed source rows. [Lean](ScaleConversion.lean) checks the equal-size variance identity and the integer-mean constraints. Neither establishes cause or intent. The most useful additional evidence would be the original analysis output and a record of the SD decisions.
