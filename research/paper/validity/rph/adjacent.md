# When the percentage and the count tell different stories

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fadjacent.md). Please use public evidence only.

The [locked screen](fractions_plan.md) took all 4,075 PubMed IDs from [the earlier frame](outside.md), including ten empty technical abstracts. It located 1,398 adjacent count and percentage expressions in 437 abstracts. Of those, 1,319 fit the precision printed, 56 missed by less than one percentage point and 23 missed by at least one. Those 23 came from 16 reports. One was a parser collision and one the known contraceptive control. That leaves 14 new large-gap candidates for this project. No priority claim.

Overall 54 reports triggered at least once. This is a retrieval count. The screen misses other syntax and can compare raw counts to adjusted or time-to-event estimates. The 40 records with small misses include two also flagged above one point. Their arithmetic is retained for follow-up without assigning fault. Extraction snapshot includes identifiers, offsets, numbers and a digest over the source texts. [Parser](adjacent.py) uses integer comparisons at printed precision, including ties.

## A reversal with two separate causes

[An ART dispensing trial](https://pubmed.ncbi.nlm.nih.gov/33340284/) assigned 977 people to the extended refill schedule and 1,173 to standard care. The abstract puts the intervention percentages first but the standard-care fractions first for both testing and viral suppression. The standard testing rate also rounds to 85.2%, not 85.1%. [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7749539/) resolves the arms.

| Outcome at 24 months | Extended | Standard | Crude difference | Published cluster-adjusted difference (95% CI) |
|---|---:|---:|---:|---:|
| Tested / assigned | 887/977 | 999/1173 | +5.62 pp | +5.5 (1.5 to 9.5) |
| Suppressed / assigned | 853/977 | 969/1173 | +4.70 pp | +4.6 (0.2 to 9.0) |
| Suppressed / tested | 853/887 | 969/999 | −0.83 pp | −0.8 (−2.5 to 0.9) |

A reader assigning fractions by sentence order would reverse the sign of documented suppression. A reader using the correct arms can still change the sign by changing the question. Documented suppression equals testing coverage times suppression among those tested. The exact symmetric decomposition assigns +5.43 points to the coverage difference multiplied by mean suppression rate among those tested, and −0.73 points to the conditional difference multiplied by mean coverage. This arithmetic does not identify causal mediation. Testing occurs after assignment and the groups tested may differ.

Grant a well-defined binary status for everyone without a measurement, including losses to follow-up. Under that simplifying assumption, all completions give a crude difference from −10.13 to +13.91 points. Death or departure can require a different endpoint altogether. [Source replay and decomposition](ascertain.py).

A [systematic review](https://doi.org/10.1371/journal.pmed.1003959) cites this report as reference 25 and explicitly considers ascertainment. In its separate three-trial dispensing synthesis, Figure 9 gives a pooled risk ratio of 0.60 (0.41–0.88) among all assigned and 0.99 (0.98–1.00) among those tested. The review calls out missing testing. No evidence here that the review propagated the abstract swap or that a guideline changed.

## Disposition of every large flag

| Source | What survived checking |
|---|---|
| [Lanreotide](https://pmc.ncbi.nlm.nih.gov/articles/PMC7199333/) | Abstract 25/53, body 27/53. Only the latter gives 50.9%. |
| [ART](https://pmc.ncbi.nlm.nih.gov/articles/PMC7749539/) | Four cross-arm pairings above. |
| [Plinabulin](https://pmc.ncbi.nlm.nih.gov/articles/PMC8796017/) | Abstract 24/51, body 23/50 for the same day-eight comparison. The latter gives 46%. |
| [Angioplasty](https://pmc.ncbi.nlm.nih.gov/articles/PMC9595582/) | Repeated 25/48 yields 52.1%, while 47% is printed. Unresolved. |
| [Bladder cancer](https://pubmed.ncbi.nlm.nih.gov/36477612/) | 61/81 gives 75.3%. 62 would give 76.5%. Which field is wrong remains open. |
| [Intubation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9856823/) | Both percentages fit the [registry's analysed totals](https://www.clinicaltrialsregister.eu/ctr-search/trial/2019-000753-31/results) of 566 and 570 instead of 575 each. |
| [Morcellation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9889322/) | Conversion table gives 5/66, consistent with 7.6%. Abstract gives 4/66. |
| [Valve replacement](https://pubmed.ncbi.nlm.nih.gov/37417229/) | Both mortality estimates exceed crude fractions. Survival estimation plausible. Do not recode as errors. |
| [Nephritis](https://pubmed.ncbi.nlm.nih.gov/37987842/) | 6/18 is 33.3%. The printed 66.6% resembles the complement. Unresolved. |
| [Lymphoma](https://pubmed.ncbi.nlm.nih.gov/39206988/) | 45/49 gives 91.84%. 45/47 gives the printed 95.74%. Denominator unresolved. |
| [Contraception](outside.md) | Known positive control confirmed against regulatory assessment. |
| [Vaccine reactions](https://pmc.ncbi.nlm.nih.gov/articles/PMC11581605/) | 15/115 and 17/119 disagree. Treating the second figures as non-events yields 15/130 and 17/136, matching both rates. Second denominator differs from 137 randomised. Hypothesis only. |
| [Paediatric analgesia](https://pmc.ncbi.nlm.nih.gov/articles/PMC11577660/) | Table includes missing responses. 65/71 and 59/67 fit. 52/63 fits 82.5%, but 12 missing from 74 would leave 62. First denominator unresolved. |
| [COPD](https://pubmed.ncbi.nlm.nih.gov/39662822/) | 212/229 gives 92.6%. Comparator total 226 elsewhere yields 93.8%. Check population before substitution. |
| [Gepotidacin](https://pubmed.ncbi.nlm.nih.gov/40245902/) | The 95 denotes confidence level. Parser false positive, retained for audit. |
| [Thoracentesis](https://pubmed.ncbi.nlm.nih.gov/40482565/) | 18/26 gives 69.2%. Using 17/26 gives 65.4% but does not fully reconcile the stated contrast. |

These checks compare representations. No raw case records were used. Counts compatible with a rate cannot be substituted as observed events without independent support. A later correction could also change the record.

[Consultation versus dispensing schedules](schedule.md) checks whether the review attached those counts to a contrast the trial made.
