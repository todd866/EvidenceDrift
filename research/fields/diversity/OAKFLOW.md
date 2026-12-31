# How much movement could Oakhurst’s genetic continuity conceal?

[How much knowledge could survive the loss of a coastal plain?](SUNDA.md)

> **Working note · open for review.** AI-assisted reanalysis of published summary statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Oakhurst%20contrasts). The joint uncertainty of the estimates and the precise reference used in Figure 3b would help refine this comparison.

**Southern ancestry persisted across a change in stone technology. How far people moved within that network remains open.** At Oakhurst rockshelter, about 7 km from the present South African coast, the [2024 study](https://www.nature.com/articles/s41559-024-02532-3) describes a transition to smaller Wilton stone tools around 8,000 years ago. The oldest genetic group precedes the transition. The next group in the comparison is already about 6,000 years old. The samples bracket the transition with a substantial gap.

A group living near the shelter could have adopted new techniques from visitors. Alternatively, people from connected settlements could have occupied it in succession, carrying similar ancestry and different skills. Both histories allow shared ancestry to persist while control of a fishing ground changes hands. Sustained replacement by a source strongly differentiated along the tested genetic contrasts is harder to reconcile with the older sequence. A Holocene series cannot locate the population that developed coastal technologies around 100,000 years ago.

## One regional affinity, two results below the stated threshold

I used [Supplementary Tables 7, 8 and 26](https://pmc-oa-opendata.s3.amazonaws.com/PMC11541196.1/41559_2024_2532_MOESM2_ESM.xlsx). Table 7 compares shared genetic drift with the sampled ‡Khomani and northern Ju|’hoan reference groups. Positive values indicate more sharing with the former in this contrast. I combined the nine Oakhurst rows with the four previously published rows labelled SA_LSA in Table 26. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11541196/) describes Z above 3 throughout the Later Stone Age sample. Table 7 uses Chimp.REF where the figure caption says Archaic. I have not established whether the labels refer to the same calculation.

| Sample | Positive F4 | Z above 3 | Equal-weight mean F4 | Conservative mean to error ratio |
|---|---:|---:|---:|---:|
| Oakhurst | 9/9 | 7/9 | 0.001765 | 3.92 |
| Earlier publications | 4/4 | 4/4 | 0.001785 | 6.51 |
| Combined | 13/13 | 11/13 | 0.001771 | 4.47 |

The two lower Z values, 2.542 and 2.950, occur in the two Oakhurst comparisons with the fewest genetic markers. Both exceed 2. All 13 reported Z values are compatible with the printed estimates and standard errors after allowing for rounding. The discrepancy concerns a universal threshold claim. The direction is consistent throughout.

For a mean of correlated estimates, its standard error cannot exceed the mean of their standard errors provided the marginal errors are valid. This follows by bounding each covariance by the product of the two standard deviations. I allowed half a last decimal place in the unfavourable direction on both quantities. Even omitting any one Oakhurst result leaves the ratio for the other eight above 3.64. This is a descriptive average of the measured contrasts over partly differing marker sets. Shared bias, sampling of relatives and uncertainty about population representation are outside that calculation.

## How distinct were the older groups?

Table 8 gives all 36 pairs among nine groups. The five older groups comprise three Oakhurst time bins, plus eastern and western groups labelled 2,000 years before present. The western group includes the youngest Oakhurst sample alongside two other sites. The eastern pair comes from Ballito Bay. These are 13 samples in total. The western group extends to about 1,300 years ago. The other four groups cover later or present-day comparisons.

The qpWave test asks whether the pair can form a clade relative to the selected outgroups. A small p value challenges that model. A large one supplies no upper bound on movement between genetically similar communities.

| Pairs | Count | p below 0.01 | p below 0.05 | Holm adjusted below 0.05 |
|---|---:|---:|---:|---:|
| Within the three Oakhurst bins | 3 | 0 | 1 | 0 |
| Oakhurst bins versus the two later coastal groups | 6 | 0 | 6 | 0 |
| Eastern versus western group | 1 | 0 | 1 | 0 |
| Five older versus four more recent groups | 20 | 20 | 20 | 19 |
| Within the four more recent groups | 6 | 5 | 5 | 5 |

The paper uses 0.01, with 0.01–0.05 explicitly flagged as borderline in Table 8. I reproduce its ten older non-rejections. **All six comparisons across time and site fall between 0.0164 and 0.0350.** They also share samples and the same reference panel. No older pair survives a Holm correction across all 36 tests. That correction is my sensitivity check. Six spreadsheet entries display zero and were treated as supplied. The largest adjusted older-versus-recent p is 0.050385. The strong contrast with later groups persists without a clear coastal versus inland boundary.

## Why eight borderline results need a joint analysis

If ten independent uniform p values were drawn under a common null, the probability of at least eight below 0.05 would be about 1.61 in a billion. Pairwise comparisons here repeatedly use the same groups. The independent calculation would be a poor basis for claiming a hidden migration.

With individually valid tests and unrestricted dependence, the expected number below 0.05 is at most 0.5. Eight or more can then occur with probability at most 0.5/8 = **6.25%**. That upper bound can be reached. Give each of the 45 possible sets of eight crossings one outcome among 720 equally likely outcomes. Give the other 675 outcomes no crossings. Each comparison appears 36 times, exactly 5%. One can use p = 0.05 minus a continuous uniform draw on (0, 0.05) for crossings and a uniform draw on (0.05, 1) otherwise.

This construction concerns the count at one threshold. It ignores the precise p values and supplies no estimate of the actual dependence. A stronger reanalysis would resample the same genomic blocks across all groups and fit an explicit migration model. A contemporaneous inland series would be essential to separate a geographic boundary from change over time.

## Replay

From this directory the [script](oakflow.py) verifies the workbook digest and emits [aggregate results](oakflow.txt). No raw genotypes or individual records are distributed.

```sh
set -eu
uv run --python 3.13 --with openpyxl==3.1.5 python oakflow.py > /tmp/oakflow.out
diff -u oakflow.txt /tmp/oakflow.out
uv run --python 3.13 --with openpyxl==3.1.5 python -m unittest test_oakflow
lean +leanprover/lean4:v4.36.0 Oakflow.lean
```

[Tests](test_oakflow.py) compare Holm adjustment with closed Bonferroni testing on an example, check rounding and enumerate the dependence example. [Lean](Oakflow.lean) checks the finite counting bound, construction arithmetic, Oakhurst ratio inequality given the rounded sums and the Holm boundary arithmetic. It does not validate genotype calls, the demographic model or marginal calibration.
