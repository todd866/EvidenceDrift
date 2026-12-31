# What changed when other papers cited Gardner?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNEED_CITATION.md). Please use public evidence only.

[Gardner et al., Tables 2–4](https://psychiatryonline.org/doi/pdf/10.1176/ajp.156.9.1385#page=4) tracked whether people believed hospitalisation had been necessary. Both downstream sources below cite the real paper. A DOI existence check would pass.

## Conditioning in the opposite direction

[The benefits and harms of inpatient involuntary psychiatric treatment, study 28](https://pmc.ncbi.nlm.nih.gov/articles/PMC12459180/) says most involuntary patients disputed the need for care. Its other observation about gratitude preserves Gardner's caution. The original paired counts with legal status available give:

| At admission | Voluntary | Involuntary |
|---|---:|---:|
| Said necessary |158|40|
| Said unnecessary |26|36|

Of those saying unnecessary, 36/62 (58.1%) were involuntary. Of involuntary patients, 36/76 (47.4%) said unnecessary. The former is a plausible origin for the summary. We cannot determine the authors' reasoning.

Table 2 has 64 initial dissenters among 267 with an admission answer. Even if both dissenters outside Table 4 were involuntary, 38 is below the 40 known involuntary endorsers. Table 2's footnote reports 270 seen again, three lacking initial answers. Table 3 excludes six missing follow-up answers and Table 4 one missing legal status. Neither the bound nor the paired percentages describe all 433 original admissions. The review lists the recruitment counts. Its majority claim is unsupported by the reported follow-up comparison. This does not overturn its broader multi-study finding about perceived coercion.

## A second outcome appears in the retelling

[Attitudes of Nurses and Hospitalized Patients, citation 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC6320377/) attaches the 52% figure to a joint judgement of necessity and usefulness. Gardner Table 3 supports 33/63 revising their view of necessity. The table is silent on the joint outcome. Zero to 33 of those 33 could also report usefulness on the evidence of that table alone. Disputing need also differs from refusing treatment. Twenty-six initial dissenters in Table 4 were admitted voluntarily.

## What disappeared even before citation?

Gardner describes a six-level response, collapsed into three negative and three affirmative categories because of bimodality. The binary shift [reproduces](REVISION_PAIRS.md). Assuming the same ordinal coding at both visits, Table 3 leaves the direction of change in intensity open for the 219 who stayed on the same side.

[Python](need_citation.py) checks both citation links and claim text against pinned XML, then uses manually transcribed Gardner counts. In one constructed example use levels 3 and 6 initially, 1 and 4 later. In another swap these pairs. The first has 33 people moving higher and 228 lower, the second 252 higher and nine lower. Both preserve every binary transition. These are extreme witnesses for the table alone. They are not estimates of the original six-level distributions. [Lean](NeedCitation.lean) checks the count bounds. The relevant comparison is ordinal and requires no equal spacing of response options.

[How many review rows identify independent patient cohorts?](COERCION_REVIEW.md)
