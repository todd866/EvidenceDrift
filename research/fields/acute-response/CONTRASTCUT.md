# Can the listed trials identify a single treatment ranking?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCONTRASTCUT.md). Please use public evidence only.

The 12 clinical response rows in [Chai et al., Table 1](https://doi.org/10.3389/fpsyt.2026.1962608) identify **16 of 36** pairwise contrasts in an additive model with exact edge differences. The other 20 cross a gap between four ECT variants and five other nodes, including sham. Changing the relative level of those two groups can reverse any selected cross-group comparison while leaving every listed trial contrast unchanged.

The [earlier audit](BRIDGEAUDIT.md) located a BT ECT versus sham link in Figure 6A that we could not match to Table 1. This check treats that link as an explicit alternative assumption.

| Inputs | What follows |
|---|---|
| Twelve listed response rows | Comparisons within each group are fixed. Each cross-group difference can vary. |
| Add one exact BT ECT versus sham difference | All 36 contrasts are fixed relative to those inputs. |
| Exclude reference 39, even with that extra difference | The level of ear stimulation (taVNS) can be set arbitrarily. There is no remaining comparison involving it. |

Reference 39 is the [nonrandomised Rong study](https://doi.org/10.1016/j.jad.2016.02.031). A valid bridge would resolve the separation of the two groups. It would leave the eligibility of that study as a separate issue.

## What Lean checks

[ContrastCut.lean](ContrastCut.lean) compares two sets of treatment scores that agree on every listed difference. The exchange law says that matching differences is equivalent to matching the two endpoint shifts. Ordinary subtraction satisfies this law. The verified paths force a shared shift within each group. The extra comparison forces those two shifts to agree.

The theorem `exactly` proves the equivalence for integer scores. For any starting scores and any requested integer gap across groups, `anyGap` constructs another assignment with unchanged edge differences. These integer examples also illustrate the ambiguity on a real log-effect scale. The within-group and extra-link proofs accept any difference operator satisfying the stated law. The counts and the separate exclusion witness are checked in `counts` and `noEarWithBridge`.

This is structural identification under a contrast-only model. It assumes exact consistent underlying differences, without requiring noisy trial estimates to agree. It supplies no precision guarantee, treatment recommendation or reconstruction of the authors' software. Additional priors or external evidence can supply information absent from the table.

## Source and verification

[Source check](contrastcut.py) compares reference numbers and both treatment labels against all 12 rows marked ① in the publisher and archived XML. It rejects a test substitution of BT ECT for tDCS in reference 49. The two copies represent one publication. The XML extraction and the clinical judgement about eligibility remain outside the proof.

Checked with Lean 4.36.0 and its standard library. The printed axiom lists for the four principal results contain only a subset of propext, Classical.choice and Quot.sound. The source check pins the exact Lean file. It does not infer whether the table or the figure reflects the original analysis.
