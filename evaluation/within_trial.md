# Which of two results gets a number in the abstract?

A [diabetic gastroparesis trial](https://clinicaltrials.gov/study/NCT03712124?tab=results) tested how much liquid participants could tolerate. Its [analysis plan](https://cdn.clinicaltrials.gov/large-docs/24/NCT03712124/SAP_001.pdf#page=14) calls for comparisons on days 14 and 28. The same two arms, with 10 and 11 participants, yielded adjusted differences of **−6.44 mL at day 14** (p=.9030) and **+98.45 mL at day 28** (p=.0042). The [abstract](https://pubmed.ncbi.nlm.nih.gov/34176722/) names both visits and quantifies only day 28. Treatment lasted 14 days. A reader looking for the effect at the end of dosing would need another source.

A [heartburn trial](https://pubmed.ncbi.nlm.nih.gov/31770139/) does the reverse. The abstract gives 72.55% versus 61.50% of days without heartburn, the comparison that missed .05. It reports a significant difference in cumulative improvement in words. An extractor collecting effect sizes would lose that result.

## Comparing outcomes inside a trial

We [followed](channels.md) 537 trials with primary tests on both sides of .05. Of these, 235 linked to 417 qualifying reports, 416 with abstracts. Only 121 trials offered two distinct primary measures with one analysis each on opposite sides of .05 and matching arm identifiers and titles. **46** of those had eligible abstracts (102 in total). This is a selected sample. A registry's primary label can differ from the protocol or the paper's hierarchy.

Each cell counts trials. “Lower only” means a numerical comparison for the measure with registry p < .05 and none for the one above .05. A verbal finding or p value alone does not qualify. The same endpoint could have been analysed differently in the paper.

| Screen | Trials | Both | Lower only | Higher only | Neither | Unclear |
|---|---:|---:|---:|---:|---:|---:|
| All | 46 | 23 | 9 | 2 | 11 | 1 |
| Matching arm counts | 25 | 10 | 4 | 1 | 9 | 1 |
| Matching time and method | 26 | 15 | 3 | 0 | 7 | 1 |
| All three matches | 13 | 6 | 0 | 0 | 6 | 1 |
| Both coded superiority | 39 | 22 | 6 | 2 | 9 | 0 |
| Lower listed first in registry | 26 | 15 | 5 | 0 | 5 | 1 |
| Higher listed first | 20 | 8 | 4 | 2 | 6 | 0 |
| One abstract | 26 | 11 | 5 | 1 | 8 | 1 |
| Multiple abstracts | 20 | 12 | 4 | 1 | 3 | 0 |
| Industry lead | 21 | 15 | 2 | 2 | 2 | 0 |
| Other leads | 25 | 8 | 7 | 0 | 9 | 1 |

The lower-p measure had a **15.2–17.4 percentage point** visibility advantage (7 or 8 extra comparisons across 46). Among the 11 clear discordances the exact two-sided sign test gives p=.0654 under independent, equally likely directions. Substituting the source-based reading below gives 10 versus 2, p=.0386. **One label moves the audit itself across .05.** Both answers belong on the record.

The ambiguous [registry title](https://clinicaltrials.gov/study/NCT05081011?tab=results) refers to attitudes toward diabetes. Its description specifies PAID-5. The [abstract](https://pubmed.ncbi.nlm.nih.gov/38039007/) calls it emotional distress and gives the exact eight-week changes (−1.9 versus +1.7). The other measure asks about attitudes toward medication adherence. The abstract quantifies actual adherence. That supports lower only. It is the sole asymmetric case after requiring identical counts, time and method.

The sponsor breakdown cuts against a simple industry explanation. The imbalance comes from other leads. Only four industry trials had one-sided numerical coverage. Sponsor, trial size, endpoint hierarchy, discipline, number of reports and abstract conventions can move together. These exploratory splits cannot assign cause. Even perfect classification here leaves 75 eligible trials without a qualifying abstract. Allow one net vote either way for each and the hypothetical contrast over all 121 ranges from −68 to +83 votes.

## Audit trail

[Retrieval](within_fetch.py) rechecked the registry analysis fields and required a single matching trial identifier in PubMed metadata or abstract, an RCT publication type and no protocol or retraction tag. [Pair selection](within_pair.py) allowed superiority and OTHER, prioritised the same nonempty time text, then method, then a deterministic hash. The frame was known before fixing the comparison. Matching counts and the three-way restriction were follow-up checks. Identical denominators cannot establish participant identity. For instance [one trial](https://clinicaltrials.gov/study/NCT03224468?tab=results) compares the same arms but restricts two outcomes to subsets of 83 and 42 people.

Gemini 4 Neon read each abstract twice with the order reversed across 42 batches. Packets omitted registry p values and sponsor fields and masked recognisable NCT identifiers and p expressions. Wording, confidence intervals and significance language can reveal results. [Scoring](within_score.py) requires a locatable excerpt containing digits for each positive. All 204 endpoint labels agreed across presentation orders. This checks order sensitivity only. A second pass by the same model can repeat an error. We reviewed asymmetric readings against source text. The table retains the original machine calls. Either linked report can supply a comparison, with one vote per measure per trial.

A separate [p-value retrieval test](within_tokens.py) held the measure fixed across two superiority analyses with the same method and arms. Of 41 eligible trials, 16 had a linked abstract. One printed both exact values, three only the lower, one only the higher, eleven neither. Requiring at least three decimal places on both sides left eight trials (one both, one higher only, six neither). Numbers collide. In [one abstract](https://pubmed.ncbi.nlm.nih.gov/38324367/) p=.01 accompanies a binary comparison of 11/63 versus 2/58. The [registry](https://clinicaltrials.gov/study/NCT04524598?tab=results) also has .01 for a continuous symptom change. A matching number alone cannot identify the analysis.

[The trial that printed all three results](responder_windows.md) shows a different limit. Even complete marginal reporting can leave the direction of sustained response undetermined.
