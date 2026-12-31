# Three reports, one count

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcount_reuse.md). Please use public evidence only.

[The review](comparator.md) says 468 people. Its live birth plot accounts for 354. Which version survived?

| Document | Meaning assigned to 468 | Source it cites |
|---|---|---|
| [German surgical review](https://doi.org/10.1007/s10304-025-00621-5) | Participants in the synthesis | Liu, ref 26 |
| [Surgical technique report](https://academic.oup.com/jscr/article/2026/6/rjag527/8719265) | Participants in the synthesis | Liu, ref 2 |
| [Recurrent miscarriage guideline](https://register.awmf.org/assets/guidelines/015-050l_S2k_Diagnostik-Therapie-wiederholte-Spontanaborte_2026-08.pdf#page=76) | Women undergoing resection | Liu, ref 112 |

Two reports repeat the review's headline. The guideline changes the meaning of the denominator. All three cite Liu directly. There is one documented source for this number. The publications can have independent clinical arguments even when the count is inherited.

The German review and the [guideline panel](https://register.awmf.org/assets/guidelines/015-050l_S2k_Diagnostik-Therapie-wiederholte-Spontanaborte_2026-08.pdf) share a name, Katharina Hancke, listed for DGRM in the panel roster. This is a possible professional connection. The references establish the common source without assuming a personal transmission route. There is no attribution here of drafting responsibility, votes or motives. [Edition comparison](lineage.md) shows stable counselling advice.

## What was checked

The extended ledger covers every ID in the original eleven-work snapshot. Eight have a reviewed citation passage. Five sampled uses discuss results or context without this count, including the [Turkish thesis](https://avesis.atauni.edu.tr/file?id=ccceff36-3e81-4f20-98f6-2c94ef739207) discussing disputed effectiveness and the [Russian table](https://zenodo.org/records/25039335/files/17.pdf#page=11) summarising statistical uncertainty. The other three are described [here](lineage.md). This is passage coding. Other portions of those documents could contain additional claims.

Three uses remain unknown. The progenitor-cell paper lists Liu in its bibliography. The French chapter and Cochrane citation remain index links. [Cochrane's public result](https://www.cochrane.org/evidence/CD008576_does-septum-resection-improve-chance-live-birth-women-childbearing-age-septate-uterus) counts one eligible randomised trial. It does not establish whether the reviewers explicitly criticised Liu. If one comparable use were resolved for each missing record, three through six of the eleven coded uses could repeat the number. This range describes missing coding only.

## How to read the graph

[Python](count_reuse.py) checks coverage and collapses overlapping paths by originating source ID. It rejects cycles and dangling nodes. Assign a claim-specific origin before using the graph elsewhere. A paper can originate one claim while copying another. [Lean](CountReuse.lean) proves the conditional coverage rule and the arithmetic impossibility of treating 468 people within a plot of 354. Neither verifies the translations or determines independence of underlying patient samples.

On Hetzner the optional source check matched the German citation anchor, both PDF passages and the Russian bibliography against retrieved files. The Turkish PDF emitted font warnings during extraction. The relevant words and reference were legible. The surgical technique report and guideline were checked manually. The [earlier replay](lineage_replay.py) covers the three XML records. Source hashes for the two PDFs in ledger order are 46580c1025cabff75a52f3e06bea24544d8b0d37b37061ff1f1a2b769c976b1c and ea29c4073d34602312d90d7706e4e779a9afce1fb16ee7dcf3da67820de81549.
