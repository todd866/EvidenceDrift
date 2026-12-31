# How many alerts would a psychiatric note classifier generate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNOTE_CHECK.md). Please use public evidence only.

A [psychiatric admission study](https://doi.org/10.1192/bjp.2024.134) tested whether a model could recover a binary clinician consensus from text. The label includes thoughts, plans or attempts identified by admission. The notes already contained clinical assessments. No prospective outcome, quality-of-care judgment or patient reaction was tested.

## A transposition with operational consequences

For Emgerman with no examples (P0), the Results give 42.6% sensitivity and **98.8% specificity**. [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11669470/) gives **89.8% specificity**. The table's balanced accuracy of 66.2% equals (42.6 + 89.8)/2. Using 98.8 gives 70.7%. Averaging the same bootstrap samples preserves this identity, and rounding cannot explain the gap. [Lean](NoteCheck.lean) checks the incompatibility. A digit swap in the prose is the simplest explanation. This concerns P0. The headline three-example result is a separate row.

Imagine 10,000 notes with 500 reference positives. Hold these rates fixed purely to illustrate workload.

| P0 specificity used | True positives | False positives | Total flagged | Fraction confirmed against the reference |
|---|---:|---:|---:|---:|
| Text | 213 | 114 | 327 | 65.1% |
| Table | 213 | 969 | 1,182 | 18.0% |

Both miss 287 reference positives. The implied false-positive count changes 8.5-fold. The total queue changes 3.6-fold. Neither is an observed deployment estimate. A different service may have different prevalence, documentation and model performance.

## Which reports were scored?

[Figure 2b](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20241221101558745-0087:S000712502400134X:S000712502400134X_fig2.png) prints 45 true negatives, 4 false positives, 8 false negatives and 40 true positives for P3. That accounts for 97 of the stated 100 notes if each contributes once. Accuracy on the printed cells is 85/97. If three outcomes were absent, assigning them all wrong or all correct gives 85–88% across 100. The 87.5% headline is a bootstrap mean, so it need not be an integer percentage. The study and [supplement](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS000712502400134X/resource/name/S000712502400134Xsup001.docx) did not resolve the three-count gap in this reading. A plotting error could also explain it.

## Does silence become a negative?

The [released parser](https://github.com/I2C9W/LLM4Psych/blob/v0.1.0/postprocessing.py#L14-L62) gathers every matching substring and defaults to false. The [analysis](https://github.com/I2C9W/LLM4Psych/blob/v0.1.0/analysis.py#L14-L44) joins on report text and maps unrecognised entries to false. Our [synthetic replay](note_check.py) reads pinned source literals and reconstructs the relevant steps with pandas 3.1.2. A single true scores positive. Repeating true twice scores negative. The German word Januar scores positive via its opening letters. Unknown scores negative. Even uppercase TRUE changes interpretation with CSV column type inference. These are counterexamples to the scoring rule. Their frequency in the actual responses is unknown.

An inner join can drop unmatched reports or multiply repeated keys. The code alone cannot explain the figure. Release aggregate counts of unique keys, unmatched records, abstentions and ambiguous responses by prompt. Require one-to-one matching and preserve unknown separately. Human review should see the original uncertainty.

## What did our own audit change?

This prospective log starts at publication. A secondary source quoting the 8.5-fold number as an observed increase in workload would introduce a new error traceable to this very audit.

[What happens after an alert reaches a clinician?](ALERT_PATH.md)
