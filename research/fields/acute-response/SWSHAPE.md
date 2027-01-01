# Could the same cancer trial table conceal opposite patterns of accumulated side effects?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSWSHAPE.md). Please use public evidence only.

Yes. We constructed two synthetic versions of [S1826 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11488644/#T2). Both reproduce every one of the 28 any-grade event counts in each arm. They even agree with one another on all 378 distinct pairs of event types within each arm. The trial table does not supply those pair counts.

| People with at least eight listed event types | Nivolumab + AVD | Brentuximab vedotin + AVD | Difference |
|---|---:|---:|---:|
| Construction A | 110/482 | 138/476 | −6.17 percentage points |
| Construction B | 165/482 | 138/476 | +5.24 percentage points |

Eight is an illustrative threshold chosen for the demonstration. Neither construction estimates what happened. They use only the table margins. Individual clinical constraints, timing, grade, and other data could rule them out. A lab abnormality and a symptom count equally here. Events accumulated during follow-up need never have occurred simultaneously.

## What survives a change of source?

Adding the published counts and dividing by people gives **6.41 versus 7.49 distinct listed event types per person**. That average is determined exactly even though clustering is unknown. In the [registry](https://clinicaltrials.gov/study/NCT03907488?tab=results) the corresponding ranges are 8.07–8.29 versus 9.18–9.20. The direction survives the [large differences in absolute counts](SWBRIDGE.md). This comparison concerns just the 28 selected labels.

We expanded ALT and AST to their full enzyme names. With only the 26 literal matches the average still favours nivolumab. For each registry term we bound the union of serious and other reports between the larger affected count and the capped sum, treating absent serious terms as zero recorded. These are arithmetic bounds, not confidence intervals. Of 28 descriptive contrasts, 26 retain direction, fever is ambiguous and fatigue moves from −3.54 to +0.64 percentage points. A sign change that small cannot establish a treatment effect. Different reporting windows and attribution rules remain possible.

## How to change the answer while preserving every pair

Take four synthetic participants with the same five background labels. Consider nausea, decreased neutrophil count and fatigue. In A, one person has none of the three and the other three have a different pair each. In B, three people have one each and the fourth has all three. Each label occurs twice and each pair once in both versions. Only B has anyone reaching eight. Repeat for 55 quartets, leaving the other 262 people and the comparator arm unchanged. Even the variance of the total label count is identical across versions within each arm.

[Lean 4.37.1](SwParity.lean) checks the quartet identities and the final ranking inequality. [The Python checker](swshape.py) uses the [pinned source reader](swbridge.py), constructs the remaining rows, and checks both matrices and pair counts. It also checks all thresholds from 1 through 28 using margins alone. For each threshold separately either ranking is possible in the paper. To minimise the number reaching a threshold k, let r people absorb up to r occurrences of each label. The remainder must fit in (n−r)(k−1) slots. Cycling through the remaining people fills those slots evenly without repeating a label within a person. Complementing all labels gives the other extreme. Exhaustive small matrices check both endpoints.

**The missing evidence is cheap to report.** A histogram by arm of the number of distinct listed event types per person would resolve every threshold here without releasing patient records. A separate histogram for severe events and a measure of duration would answer different clinical questions.
