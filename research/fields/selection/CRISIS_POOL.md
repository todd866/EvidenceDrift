# Did patients experience less pressure, or fewer legal orders?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCRISIS_POOL.md). Please use public evidence only.

The [2019 review](https://doi.org/10.1192/bjo.2019.28) found fewer compulsory admissions after crisis planning. Its narrative synthesis reports no detectable difference in perceived coercion in Thornicroft and in Lay at 12 months. Neither finding establishes equivalence. A voluntary admission under threat of detention can count as a success on the legal measure even if the patient experiences little choice.

## Two protocols for the same French trial

The [published DAiP protocol](https://doi.org/10.1186/s12888-019-2416-9) lists perceived coercion among secondary measures. In the [results article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9171654/) the phrase occurs in a recommendation for future research. I could not locate a separate perceived-coercion result in its eMethods or tables, or a corresponding distinct measure in section 2.2 of the attached trial protocol version 4 dated 23 September 2019. The latter operationalises coercion through involuntary admission in section 2.1. These documents differ. We cannot infer that investigators collected and suppressed a result. Empowerment, recovery and felt pressure answer different questions.

The [economic report](https://doi.org/10.1017/S2045796023000197) gives 45.41 versus 57.08 psychiatric hospital days, difference −11.67 (95% CI −21.95 to −1.39). It concerns the same people. It cannot provide independent replication or resolve the [admissions denominator problem](CHOICE.md).

## What changes when adding France?

[Code](crisis_pool.py) uses Figure 3 of the review plus the complete DAiP primary counts. This is a targeted addition to a historical synthesis, not a current systematic search. The trials vary in intervention, law and follow-up. We estimate risk ratios for at least one compulsory admission over each trial's own follow-up. Inverse-variance log risk ratios, Paule–Mandel variance and modified Hartung–Knapp intervals with a variance multiplier floor of one give the following sensitivity results.

| Trials | RR | Normal 95% interval | Modified HK 95% interval |
|---|---:|---:|---:|
| Original five | 0.752 | 0.609–0.929 | 0.558–1.014 |
| Original except Lay | 0.778 | 0.598–1.012 | 0.508–1.193 |
| Five plus France | 0.725 | 0.612–0.860 | 0.580–0.906 |
| Five plus France except Lay | 0.740 | 0.615–0.890 | 0.569–0.961 |

The original normal approximation reproduces the published summary to two decimals. The review identified attrition in Lay, which measured readmission in follow-up respondents. Adding France makes the interval less sensitive to this exclusion.

## How much does missing overlap matter?

[Dutch trial Table 3](https://doi.org/10.1371/journal.pone.0091882.t003) reports patients with voluntary, emergency and court-ordered admissions. The latter two are compulsory. A patient can appear in more than one category. Taking the union of all three to be all admitted patients, the possible compulsory count is at least the largest of emergency, court and any minus voluntary, and at most the smaller of any and emergency plus court. Applying this within each randomised arm gives 27–37 of 139 intervention and 21–33 of 73 controls. Figure 3 uses 27/138 and 21/73. The review allowed author queries. We cannot tell whether overlap was measured directly, and the one-person denominator difference remains unresolved.

Using 139 and enumerating all 143 count pairs, the six-study pooled RR spans 0.662–0.756 and even the largest modified HK upper limit is 0.944. Also dropping Lay, RR spans 0.661–0.778 and the upper limit can reach 1.033. Thus direction is stable across these cases while conventional significance depends on combined choices.

A separate apparent transcription error concerns **any** admission. The printed 57/139 versus 33/73 gives Pearson χ²=0.345 and Cramér's V=0.040. The table prints χ²=0.3 and V=0.34. Those cannot both describe the stated pooled two-by-two comparison. We used event counts throughout.

[How formal status and reported pressure diverge](PRESSURE.md) checks two patient studies and formalises the cross-cultural measurement limit.
