# Does selection persist within the same antidepressant?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FWITHIN.md). Please use public evidence only.

Yes, in [Turner et al.'s historical FDA cohorts](https://doi.org/10.1371/journal.pmed.1003886). The [104 classifications](https://doi.org/10.1371/journal.pmed.1003886.s012) let us compare positive with nonpositive trials of each product. All 16 have both. This addresses the possibility that the aggregate pattern arose because drugs with more positive results happened to have more complete publication programmes.

| Endpoint | Higher for positive trials | Equal | Lower | Mean gap across products |
|---|---:|---:|---:|---:|
| Published | 12 | 4 | 0 | 50.10 percentage points |
| Published with portrayal matching regulator | 14 | 2 | 0 | 77.99 percentage points |

The second row counts missing trials as failures to reach readers in agreement with the regulator. It combines availability and portrayal. Of 52 positive trials, 51 reached readers as positive. Of 52 nonpositive trials, 28 were missing, 13 appeared positive and 11 reached readers as nonpositive. Trial-weighted gaps thus differ from the equal-product averages. The [source audit](README.md) discusses pooled articles and an older classification discrepancy.

Publication tied for fluoxetine, paroxetine CR, levomilnacipran and vortioxetine. Only the last two also tied on transparent reporting. Combining CR and XR with the corresponding paroxetine and venlafaxine products leaves 11 higher, three tied and zero lower for publication, with a 50.83 point gap. Omitting any one of the original 16 gives 46.78 to 53.44 points. The 12 older products average 56.81 points, the four newer ones 30.00. For newer products alone dropping one yields 6.67 to 40.00 points. These cohorts cannot establish a time trend independently of drug mix.

## What uneven counts can explain

[Code](within_drug.py) holds fixed the number of trials, positive results and publications per product. Under independent uniform allocation of publication slots within each product, the number of published positives is hypergeometric. Convolving those distributions with exact rational gaps gives a probability of 1.35 × 10⁻⁸ for an absolute equal-product mean publication gap at least this large. This exploratory reference assumes trial exchangeability within product and independence across products. Joint publications, shared sponsors, differences in trial design and calendar time can violate those assumptions. We did not randomise which trials were favourable. The calculation gives no probability of wrongdoing.

## What would connect this to a limit of measurement?

These data show selection after results exist. They lack a prospective measure of how many clinically different interpretations the trial could distinguish. To test the proposed mechanism, code protocols blind to results for whether they separately measure symptom change, functioning and patient priorities at the same follow-up. Record prespecified decision rules for discordance. Compare registered with reported conclusions, including missing studies, within indication, intervention and era. Test whether a favourable switch is more frequent when observed outcomes disagree and the protocol left their priority open. Count departures in both directions. A null or reversed interaction would weaken this specific mechanism even if publication bias persisted.
