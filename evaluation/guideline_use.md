# What did the guideline use?

**Follow-up** · [Second readings and wrong-title controls](passage_recall.md)

A search of PubMed found 129 trials cited by at least one guideline. **We located an explicit comparison of outcomes between randomised groups for 65 trials.** Fourteen of those passages also linked the result to a particular recommendation. The remaining 64 trials are unresolved. Some were mentioned only for background in the passages we found. Others had no accessible passage.

That difference matters for an evidence engine. In [one guideline](guideline_changes.md) the right trial is cited, the intervention is right and the safety comparison runs backwards. In [another](scored.md) the drug is right and the trial identity is wrong.

## What can we establish from incomplete coverage?

| Trial-level count | Registry p < .05 | Registry p > .05 |
|---|---:|---:|
| [Original registry comparison](trial_reach.md) | 392 | 692 |
| Linked randomised trial paper | 237 | 280 |
| Guideline citation in PubMed | 78 | 51 |
| Located in-text reference | 68 | 41 |
| Model nominated a comparison | 44 | 27 |
| Accepted after passage check | 43 | 22 |
| Both first readings found a comparison and the nominated passage passed | 37 | 17 |
| Both picked the same passage and it passed | 22 | 13 |
| Accepted passage explicitly tied to a recommendation | 10 | 4 |

**Count all registry trials.** Even if every higher-p candidate qualified, the rates would be at least 43/392 (11.0%) against at most 51/692 (7.4%) via this route. The smallest compatible gap is +3.60 percentage points. Accepting only the 37 cases identified at trial level by both readings still clears the threshold of 29. Requiring the readers to have picked exactly the same passage leaves only 22 on that side and loses the guarantee.

**Start from linked papers.** The same 43 and 51 now give 43/237 (18.14%) versus 51/280 (18.21%). One more verified lower-p trial would clear the worst-case threshold of 44. With the evidence in hand, the gap can range from −0.07 to +25.05 percentage points. [The bound](trial_reach.md#what-did-the-guideline-take-from-the-trial) allows every unverified candidate to qualify or fail independently.

The data establish a difference across the captured route from registration to visible discussion, conditional on accepting the readings. We cannot locate it specifically in the choices guideline writers made after publication. The bounds assume that accepted readings are correct and that the indexed candidates are the outer limit of this route. They do not cover unindexed guidelines, different linkage rules or the whole literature.

## What counted

We required a passage to report a comparative result from the particular randomised study, including a null finding or a safety outcome. A result can qualify even when the guideline misstates its magnitude. A table listing doses, a general claim about a drug class or a reference to a pooled analysis alone did not qualify. An explicit practice recommendation required a visible link to the outcome. We did not observe what a panel would have recommended without the trial.

The registry p value identifies a trial group. The passage could discuss another outcome or time point. A lower p value can reflect harm. This screen does not establish preference for beneficial findings or for the particular registry test.

## Reading and checks

We grouped 535 excerpts from 274 report–guideline links into 109 trials. The readers saw the cited title, citation anchor, section and surrounding passage. We withheld the registry p value, sponsor classification and registry identifier. Trial names, statements of significance and numbers in the text could reveal the likely group. Aggregate results and two pilot examples were already known.

Gemini read all available excerpts in 14 batches and nominated one passage per trial. A separate Codex pass screened a ranked excerpt per trial with additional context checks, then inspected Gemini's positive nominations against the cited titles and anchors before joining the group labels. Both passes used the same extracted material. They differ in coverage and do not constitute independent human validation. We accepted 65 of 71 nominations. All 65 used direct citation anchors. A single winning example can undercount recommendations in other passages.

The [allocation screen](guideline_counts.py) retrieved 132 cited abstracts. The English-language patterns extracted a unique plausible allocation count in 41. It found the [gastric cancer and diabetes examples](guideline_changes.md) after those had been spotted during reading. This was a development set. An earlier rule mistook 1,564 screened for 1,069 randomly assigned in KEYNOTE-966. The [test suite](../tests/test_guideline_use.py) now checks that this wording triggers abstention. No prevalence or accuracy estimate follows from these two matches.

[Masking, source validation and bounds](guideline_use.py) · [Coverage and retrieval](trial_guidance.py) · [Wider trial cohort](channels.md)
