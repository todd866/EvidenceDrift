# One ICU becomes a national survey

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FICU_NETWORK.md). Please use public evidence only.

Working note 29 December 2026 UTC. The [source](https://doi.org/10.1371/journal.pone.0278175) describes one Moroccan ICU and explicitly cautions against extrapolation to other ICUs. A [later article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13627934/#bib0010) characterises the cited work as a nationwide survey across tertiary hospitals. Reference 10 is the sole anchor in that paragraph. Its DOI and PMID match the source, and the two percentages in the description match the source abstract. The later study itself has its own setting. This finding concerns its account of the earlier work.

The 2025 [mortality review](DEATHS_AND_SURVIVORS.md) correctly gives the setting as a single centre. Its separate survivor/death discrepancy shows how the same source can lose different information along different paths. A [2024 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11200443/#B21-antibiotics-13-00545) preserves the Moroccan ICU and the adjusted OR 6.4, but describes the exposure more broadly as bacterial pneumonia. The original adjusted result concerns superinfection. Clinical shorthand is plausible. These two effect estimates cannot be interchanged.

All six Europe PMC records directly citing PMID 36454978 were inspected. A missing PMCID was recovered by DOI lookup and verified against PMID 38927211. No second extraction of the disputed 54/149 mortality fraction was located. The remaining links were an indirect citation in a range (41013316), general background (40426582) and a grouped comparison (38978710). Gemini independently compared supplied passages about the national scope and adjusted effect. No human review.

## Extending the screen

The [network pass](icu_network.py) starts with the ten studies in [Table 3](https://doi.org/10.3390/v17060851). We queried Europe PMC for each source using its MED citation index. The 480 links reached 452 records. We joined 257 full texts by consistent article identifiers. Of the other records, 154 lacked a MED/PMC join and 41 failed retrieval. Of 278 links in the retrieved set, 268 had unambiguous reference IDs and 264 yielded citation contexts. Six conflicting or duplicated identifiers were held back and four lacked an ID match.

The scope check classified 685 contexts, of which 632 lacked a setting cue, 42 mentioned multiple sites, nine mentioned one and two included both. Two source settings were left unknown. Four links were nominated. Three did not support the apparent contradiction on inspection.

| Citing PMID | Why the scope screen fired |
|---|---|
| 42824716 | The nationwide claim applies to the cited single-ICU cohort. |
| 36718563 | The single hospital is the citing investigators’ own setting. |
| 36289906 | A nearby French cohort is described as monocentric. |
| 37374189 | The multicentre description is for the next cited paper. |

A paragraph gives good search coverage but a poor unit for attributing a claim to a study. No precision or prevalence estimate is justified from this exploratory case-selected screen.

## When bibliographic agreement fails

[One citing article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310448/) associates two different PMIDs in references 15 and 16 with the same DOI in the archive XML. [PMID 20203241](https://pubmed.ncbi.nlm.nih.gov/20203241/) matches the printed DOI. [PMID 21315057](https://pubmed.ncbi.nlm.nih.gov/21315057/) describes a different work. Shared identifiers alone cannot establish repeated evidence.

An especially informative example is the [Cochrane update](EDITION_ROUTES.md). The narrative distinguishes two editions, but their biomedical identifiers collapse onto one. That observation motivated a separate comparison across the forward citations to both editions.
