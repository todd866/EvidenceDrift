# How 468 participants became 468 operations

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Flineage.md). Please use public evidence only.

The [2026 German, Austrian and Swiss recurrent miscarriage guideline, p. 76](https://register.awmf.org/assets/guidelines/015-050l_S2k_Diagnostik-Therapie-wiederholte-Spontanaborte_2026-08.pdf#page=76) cites [Liu et al. as reference 112](https://register.awmf.org/assets/guidelines/015-050l_S2k_Diagnostik-Therapie-wiederholte-Spontanaborte_2026-08.pdf#page=151) in the rationale immediately before recommendation 3.3.E19. Its wording, “468 Frauen mit einer Septumresektion”, describes 468 women with a septum resection. The review reports 468 across studies. Its [live-birth plot](comparator.md) includes 354 across both columns, with just 202 in the designated resection column. One supposed observation group also underwent surgery. Neither column measures actual procedure receipt reliably. Even counting everyone plotted as treated could not yield 468.

## What changed across editions?

| AWMF 015-050 | Action for uterine septum in recurrent miscarriage | Panel agreement |
|---|---|---|
| [May 2022, 3-3.E12](https://pmc.ncbi.nlm.nih.gov/articles/PMC10321417/) | Discuss risks and benefits of observation and hysteroscopic surgery | ++ (>75% through 95%) |
| [May 2026, 3.3.E19](https://register.awmf.org/assets/guidelines/015-050l_S2k_Diagnostik-Therapie-wiederholte-Spontanaborte_2026-08.pdf#page=76) | Discuss risks and benefits of observation and hysteroscopic surgery | +++ (>95%) |

The recommendation to counsel on both options predates the 2024 review. The reported consensus category rose. These votes concern counselling, not the efficacy of surgery. Panel membership, voting denominators and other evidence may differ. We cannot attribute the shift to the citation, infer that confidence in surgery increased or infer a change in actual care. Comparison is restricted to the numbered recommendation, not every sentence of surrounding advice.

## Other uses of the same review

* [Dysmorphic uterus cohort, discussion, ref 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC12560436/) describes a synthesis of RCTs. An observational cohort supplies 35.3% of live-birth weight, and the second randomised comparison has two surgical arms.
* [Embryo transfer timing review, discussion, ref 41](https://pmc.ncbi.nlm.nih.gov/articles/PMC12004846/) invokes the lack of demonstrated benefit of resection in support of a timing result. Comparing surgery to observation does not compare transfer intervals after surgery.
* [Metroplasty commentary, ref 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC13575362/) cites Liu in a group supporting selective management. No transfer of the disputed count identified in that passage.

## Coverage and controls

[OpenAlex discovery query](https://api.openalex.org/works?filter=cites:W4400896644&per_page=100&select=id,doi,title,ids,open_access,publication_year) returned 11 records. Ledger retains all eleven. Seven were index links only in this first pass. See the [expanded audit](count_reuse.md) for current coverage. This convenience subset cannot estimate prevalence. The guideline edge was checked manually against the German registry version of the indexed guideline, including its bibliography. The publisher translation was not independently checked. The earlier edition is a historical control outside this citation set.

[Code](lineage.py) checks the complete captured page, links full DOI references to body paragraphs in three PMC XML documents and compares the manually coded recommendations. [Replay](lineage_replay.py) rechecks the pinned XML and links from the frozen IDs. Agreement codes, translation and citation meaning require human judgement. Raw OpenAlex snapshot SHA256 77af04f6abb6dc74549a7958ca43c5ccc79be4da85703636798ffd16ae205b3f.
