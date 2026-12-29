# One trial changes the conclusion

Do guidelines discuss more trials with registry p-values below .05? Among trials with a linked paper, the strongest claim we can make changes when we tighten a single attribution rule.

| Evidence of a comparison in a guideline | Registry p < .05 | Registry p > .05 |
|---|---:|---:|
| Linked trial reports, counted by trial | 237 | 280 |
| At least one indexed guideline citation | 78 | 51 |
| [Original accepted readings](guideline_use.md) | 43 | 22 |
| After checking every remaining located passage | 44 | 23 |
| Also require a positive reading with the real title and no positive with its substitute on the same passage | 43 | 22 |
| Separately require a numerical comparison according to the model | 32 | 9 |

Suppose every unresolved citation on the higher-p side contained a comparison and none on the lower-p side did. The new minimum gap is 44/237 − 51/280, or **+0.35 percentage points**. Drop one lower-p attribution and that bound becomes **−0.07 points**. The direction is then unresolved. Neither calculation addresses sampling uncertainty or citations outside this index. The stricter readings need not retain the same trials as the original screen.

Across the [full registry cohort](trial_reach.md), the stricter count still gives 43/392 against at most 51/692. Much of the difference can arise before a guideline writer sees a paper. This design cannot separate publication, indexing, relevance, trial size or editorial preference. Nor does quoting an effect establish that it changed a recommendation.

## How often does the wrong title work?

We kept the original decisions and knew the threshold of 44 when we designed this check. We selected one accepted passage for each of 65 trials and all 134 located passages for the other 44 trials with in-text links. For each we substituted the closest distinct title from another trial by Jaccard similarity of word sets. Gemini read the 199 originals and 199 substitutions in separate batches with the trial IDs, registry results, previous decisions and swap labels hidden. Wording could still reveal the match.

| Gemini reading | Numerical | Qualitative | Uncertain | Mismatch |
|---|---:|---:|---:|---:|
| Previously accepted | 40 | 25 | 0 | 0 |
| Remaining passages | 6 | 12 | 116 | 0 |
| Substituted titles | 1 | 2 | 27 | 169 |

All three wrong-title positives were positive with the real title too. Two came from the ten most similar pairs and all three from the first 50. Two substitutions involved tocilizumab in COVID-19 and one involved finerenone in diabetic kidney disease. In the [liver guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC8524065/), reference 35 reports one trial and the very next sentence discusses COVACTA at reference 36. A reader can recognise a true statement about the substituted study and still attach it to the wrong reference. These controls test the link at the marked anchor. They do not estimate a general false-positive rate.

Of 18 new nominations, six survived a separate source check for an explicit anchor and a trial-specific randomised comparison. They contributed just two trials. Grouped evidence, open-label follow-up and [misattribution](scored.md) were reasons to withhold credit. We froze those decisions before joining the registry labels. Both reading stages used AI. Repeated passages, translations and shared trials make these observations dependent.

The distinction between use and accuracy matters. The [heart failure comparison](kidney_retrieval.md) counted as use even when the guideline gave the wrong percentage. An audit that rewarded only faithful summaries would miss exactly the propagation we want to investigate.

[Masking, prompts and scoring](passage_recall.py) · [Attribution tests](../tests/test_passage_recall.py)
