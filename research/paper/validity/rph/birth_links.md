# What a registry-only search misses

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fbirth_links.md). Please use public evidence only.

Of 574 completed records, 20 had a numeric live-birth title hit on ClinicalTrials.gov. We found another **56** with numerical live-birth outcomes in linked MED abstracts. Forty-eight of the 56 had no registry results at all. Eight posted results but lacked the registry title hit. These are trial-level visibility counts. We did not require one particular live-birth definition, denominator or a statistically significant difference.

| Lead sponsor | Completed | Any linked PMID | Registry hit | Additional in abstracts | Union |
|---|---:|---:|---:|---:|---:|
| Industry | 86 | 44 | 8 | 9 | 17 (19.77%) |
| Other classes | 488 | 201 | 12 | 47 | 59 (12.09%) |

The [registry gap](full_frame.md) was +6.84 percentage points. After including abstracts it is +7.68. We found more than the 34 additional other-led outcomes needed to erase the original gap **if industry gained none**. Industry also gained nine. At 17 visible industry records it would now take 97 visible other records to meet or exceed the industry rate, another 38 if industry held still.

## Sensitivity to attribution

* Require a literal trial identifier in the matching abstract for additions. This removes one industry and four other additions. The union becomes 16/86 and 55/488.
* Include all four limited links (subgroups, a composite, or an association). The union becomes 18/86 and 62/488. Five records tied to two shared papers remain unresolved. Assigning one pooled result to every constituent trial would multiply evidence.
* A word search alone finds 179 matching trial–PMID pairs covering 115 trials. Three trials supply 37 such pairs. [NCT01573858](https://clinicaltrials.gov/study/NCT01573858) has seven matching abstracts. We count one witness, [the randomised trial report](https://pubmed.ncbi.nlm.nih.gov/28655015/). A paper mentioning several trials creates multiple links. Counts of links are neither distinct papers nor independent observations.

[The progesterone trial](https://pubmed.ncbi.nlm.nih.gov/33992421/) gives live-birth proportions by arm even though [its registry record](https://clinicaltrials.gov/study/NCT02254577) had no registry results in the snapshot. [The high-responder trial](https://pubmed.ncbi.nlm.nih.gov/32416978/) reports cumulative live birth despite a registry title miss. For contrast, [a review of antioxidants](https://pubmed.ncbi.nlm.nih.gov/35506389/) could not supply individual outcome rates for each linked trial.

## Scope of the audit

[Plan](birth_links_plan.md) at f83387d. [Acquisition](birth_links_fetch.py) collected 351 distinct PMIDs from RESULT and DERIVED links and searched Europe PMC MED abstracts by NCT ID. The combined set contains 365 articles and 398 trial–article pairs. The link ledger preserves routes and hashes of normalized abstracts. The trial ledger retains all 574 records. Raw joined snapshot SHA256 72f42acfa554607438f8bc32cb7c94c7fba99c6bda516f54db12a3de11fbe684. Cached API pages are private. A new retrieval can differ.

[Screen](birth_links.py) uses live birth and liveborn variants. [Adjudication](birth_recovery.py) selects one manually reviewed numerical witness per additional trial, accepting an arm rate, trial rate or between-arm effect. Protocols, selection on already having delivered, background statements and test p-values alone do not qualify. For records already captured in the registry, abstract hits were not adjudicated for this incremental search. For other records, a status describes the selected witness or exclusion reason, not every linked paper. Linkage and classification are a single-reviewer screen, not independent full-text validation.

No hit can reflect missing IDs, unavailable abstracts, different wording, a result confined to a full text or another reporting channel. The design does not identify publication probability, deliberate withholding, trial quality or a causal sponsor effect.

## Correction and independent reading of excerpts

The earlier 49 additions undercounted by seven. A markup filter could swallow text from a statistical inequality through a later greater-than sign. Six additions followed repair and rescreening. An earlier Gemini pass also prompted a reread of [PMID 25740882](https://pubmed.ncbi.nlm.nih.gov/25740882/), which had been misclassified as qualitative. The cohort and 398 links stayed fixed. No additional unmatched link contained the standalone abbreviation LBR or LBRs.

Gemini 4 Neon read [two packets](blind_birth.py) covering candidates 1–48 and 49–100 after correction. We withheld sponsor fields and decisions. Titles and excerpts could still identify studies. Y denotes a numerical result, N absence and U uncertainty. Both screens accepted 56 but only 53 overlapped. Of 100 candidates, 41 were negative or uncertain in both. This measures disagreement conditional on retrieval. It cannot validate missing records or substitute for independent human review.

* For [RITA](https://pubmed.ncbi.nlm.nih.gov/40714031/), Gemini returned U twice. The report identifies the two age-defined trials separately and maps them to distinct IDs. We retained both. In [the diet trial](https://pubmed.ncbi.nlm.nih.gov/26561614/), we counted three births following spontaneous pregnancies in the intervention arm. This cannot establish IVF success. Dropping all three disputed inclusions yields 15/86 versus 58/488.
* Gemini accepted [RIOT](https://pubmed.ncbi.nlm.nih.gov/37699851/) twice. Its results cannot be assigned separately to the two linked records from the abstract. It also accepted [264 minimal-stimulation patients](https://pubmed.ncbi.nlm.nih.gov/28620528/) as trial-wide. We excluded this selected population. A follow-up search found [a possible parent trial](https://pubmed.ncbi.nlm.nih.gov/26259908/) with 285 and 279 allocated. That lead is outside the frozen search and needs linkage confirmation.

A [review sensitivity analysis](ivf_bundle.md) follows the minimal-stimulation lead outside this search.
