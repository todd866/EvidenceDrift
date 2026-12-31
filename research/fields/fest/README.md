# What would distinguish a response to a particular relationship from a response to attention?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Ffest%2FREADME.md). Please use public evidence only.

A stranger reminds you of someone important. You start predicting how they will react and behaving more like the person you are with that other person. [A face resemblance experiment](https://pubmed.ncbi.nlm.nih.gov/20424093/) manipulated a cue and reported both kinds of change. That gives transference a testable meaning. Familiarity, expectancy and ordinary associative memory remain rival explanations. Whether discussing the pattern in therapy helps is a different experiment.

## One randomized cohort, two reports

[The 2006 FEST paper](https://hewittlab.sites.olt.ubc.ca/files/2020/04/Hoglend-2006.pdf) compared dynamic psychotherapy with and without transference interpretation in 100 patients. It found no significant overall time by treatment interaction. Figure 1 gives the denominators for the low Quality of Object Relations subgroup. The accompanying text gives the number meeting the clinical change criterion on **both** primary outcomes at treatment end.

| Low QOR | Both | Did not meet both | Total |
|---|---:|---:|---:|
| With interpretation | 5 | 20 | 25 |
| Without | 0 | 19 | 19 |

[Lean](Results.lean) reproduces the reported 0.06. Conditioning on five changes in 44 patients, 53,130 of 1,086,008 allocations place all five in the first arm. Another 11,628 put all five in the second. The directional tail is 0.04892 and the probability-ordered two-sided tail is 0.05963. Switching tails after inspection would cross 0.05. The authors reported the two-sided value. This subgroup calculation cannot test moderation by itself.

[The 2008 follow-up](https://www.vvpt.be/files/publicaties/hoglend-et-al-2008.pdf) uses the same cohort. It reports a moderator effect in the longitudinal model. The low-QOR mean differences on the Psychodynamic Functioning Scales alone were 3.1 at termination, 3.0 a year later and 2.2 three years later. The last 90% interval ran from −1.1 to 5.4. A continuous score, a joint responder count and a longitudinal interaction answer three different questions. Pooling these as independent confirmations would count the patients repeatedly.

## What would we have to observe?

[Real.lean](Real.lean) separates two questions that can each defeat a study.

* **Which input drives the response?** One model responds to relationship-specific cues. The other responds to generic salience. Both rotate a two-coordinate state by a quarter turn per step and add the selected input. For any starting state and any sequence of paired intensities, even the full states coincide. An opposed pair of inputs gives opposite first responses from rest. More generally, the first coordinates disagree exactly when cue intensities differ at a common state.
* **Does the response persist?** An immediate reset model agrees with the oscillator on the first response from rest. Two quiet steps later it predicts zero while the oscillator predicts the negative of the initial pulse. Many other processes could produce a delayed reversal too.

The five-unit pulse and threshold ranks deliberately reproduce 5/25 and 0/19. They are synthetic. No cue intensities, phase, individual ranks or session dynamics were estimated. The pairing assumption is a hypothesis about what the table leaves open. The theorem concerns this table and these rivals. It does not assert that cues actually coincided throughout FEST, that people are oscillators or that psychoanalysis is correct.

## A design that risks losing

Use a participant's nominated relationship and another participant's matched cue. Cross personal resemblance with generic salience. Include a familiar person of comparable valence outside the target relationship. Match attention and measure recognition separately. Lock predictions about the specific expectations and self-descriptions that should recur before showing targets. Counterbalance sequences, record the immediate response and two fixed lags, then test on held-out participants and relationships. Compare generic salience, associative memory, monotone decay and phase-sensitive models on identical observations. Estimate time scales on training data only.

If generic cues predict equally well within a prespecified equivalence margin, the proposed relationship-specific advantage loses. If the predicted delayed sign reversal fails, the quarter-turn model loses independently. A test of Lacan would need an additional prediction about symbolic position or language that survives the same controls. Neither the clinical trial nor a face effect supplies it.

## A systematic review counted one group twice

[The 2024 review](https://iris.uniroma1.it/retrieve/1ec64988-ffab-4335-9823-40e01eefffe9/Yilmaz_Transference_interpretation_2024.pdf) groups the FEST follow-ups under one entry. Elsewhere in Table 1 (printed pp. 82–84) it identifies Fischer-Kern 2015 as using the same sample as Doering 2010, yet includes both rows in its participant arithmetic. [The secondary paper](https://www.cambridge.org/core/journals/the-british-journal-of-psychiatry/article/transferencefocused-psychotherapy-for-borderline-personality-disorder-change-in-reflective-function/47D584C373087BEF6E863507B4C09C15) explains that missing audio recordings left 92 of 104 participants assessable at baseline.

| Table 1 accounting | Entries | Sample sizes summed | Female counts summed |
|---|---:|---:|---:|
| All rows, reproducing the review | 21 | 1,013 | 832 |
| Count the parent sample once | 20 | 921 | 740 |

[Lean arithmetic](Real.lean) checks both columns from all 21 rows. The second line gives ceilings for distinct individuals represented by those entries, conditional on the source linkage. Further overlap could lower them. This does not estimate total enrollment across all parent trials. For example the FEST entry lists 52, while the trial randomized 100.

Keep both reports for their different outcomes. Use the parent cohort once for head counts. The review's 13/21 headline counts studies with at least one significant improvement. The paper acknowledges mixed outcomes. The participant correction alone cannot tell us how to recode those votes or establish a change in clinical advice. One AI extraction, pending independent review.

## Can the 13 favourable votes be recovered from the stars?

Table 1 defines an asterisk as p < .05. [The XML check](review.py) matches each row to [the Lean transcription](Real.lean) by label, sample size, female count, measurement method and outcome asterisks. The review's section on experimental control identifies the two externally rated entries as manipulating delivery.

| How the review determined whether interpretation occurred | Rows with any starred outcome | Rows |
|---|---:|---:|
| Assumed from therapy type | 7 | 7 |
| Delivery varied and externally rated | 0 | 2 |
| Other methods | 8 | 12 |
| All | 15 | 21 |

The abstract reports 13 favourable entries. Significance alone cannot reconstruct that vote. For instance, Connolly 1999 has two starred depression measures and the review describes a negative association. If every favourable vote required a star in Table 1, at least five of the thirteen must come from entries that assumed exposure. Lean checks that conditional bound. If votes include unstarred outcomes, the bound need not hold.

This is an audit of what the review records. Differences in patients, comparisons, measures and repeated samples prevent a causal comparison of the three rows. A whole therapy can work without identifying the contribution of a particular technique. No star does not establish no effect. Reconstructing the exact vote requires the direction, comparator and time point for each outcome. Counting stars cannot recover the number of analyses attempted.

## A negative result changes its subject

Removing Connolly 1999 and Schut 2005 from the 15 starred rows gives 13. Both appear in the review's adverse discussion. That reconstructs a possible tally, not a verified coding key.

[Connolly 1999, Discussion](https://www.researchgate.net/publication/224046460_Relation_of_Transference_Interpretations_to_Outcome_in_the_Early_Sessions_of_Brief_Supportive-Expressive_Psychotherapy) describes a poorer outcome association confined to patients with lower interpersonal relationship quality. [Schut 2005, pp. 502–503 and Table 1](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/6/129281/files/2024/02/Schut-et-al.-2005-4efd2088186b9cff.pdf) explicitly pooled transference and other interpretations. The review attributes the adverse global functioning association to transference frequency. In the original, raw frequency had no significant association. The proportion of **all** interpretations had partial r = −.50 with GAF at the exploratory .10 threshold. The .05 finding was a different outcome, WISPI, r = .62. Higher WISPI scores are worse.

Across 14 sessions the printed means imply 32 transference interpretations among 348 total, assuming integer counts and ordinary rounding. Lean checks those totals and the algebra for an unrestricted sum of residual cross-products. Correlations themselves do not add.

[The numerical witness](pooling.py) holds the outcome, baseline, session lengths and total interpretations fixed. It matches the reported means and sample SDs for turns and both counts, the zero and at-most-one fractions, 90.8% outside transference, and both WISPI partial correlations (.25 for frequency and .62 for proportion). It interprets 14.4% as the mean of session proportions, since the ratio of the two published means gives 13.2%. Reassigning the same 14 specific counts yields partial correlations of −.328 and +.657 for the transference proportion. These are constructed examples, not bounds or patient estimates. The construction does not fit other endpoints or recover individual records. The review cannot get a technique-specific sign from these summaries alone.

## A second shared trial changes the ceiling

[The investigators' account of the Cornell trial](https://levylab.la.psu.edu/wp-content/uploads/sites/9/2022/01/Changeinattachmentandreflectivefunctioninborderlinepatientswithandwithoutco-morbidnarcissisticpersonalitydisorderintransferencefocusedpsychotherapy.pdf) links Clarkin 2007 (clinical outcomes) and Levy 2006 (attachment and reflective function) in its summary of the Cornell-N.Y. RCT. This is a direct link beyond the matching sample sizes. [Levy 2006](https://levylab.la.psu.edu/wp-content/uploads/sites/9/2022/01/Changeinattachmentpatternsandreflectivefunctioninarandomizedcontroltrialoftransference-focusedpsychotherapyforborderlinepersonalitydisorder.pdf) describes 84 women among 90 participants. The review lists 83 for Clarkin and 84 for Levy. Preserve the discrepancy.

After grouping both documented pairs, the 21 rows represent 19 groups with **at most 831 distinct people** (1,013 − 92 − 90). Keeping one Cornell row or the other gives female totals of 656 or 657. These are alternative sums, not verified counts of distinct women.

[Lean](Real.lean) enumerates every way to select 13 of the 15 starred rows. Assume that one favourable report suffices for a group, and merge only these two pairs. Of 105 possible selections, 55 give 11 favourable groups, 46 give 12 and four give 13. These are counts of possibilities, not probabilities. Omitting Connolly and Schut gives 11/19 (57.9%). Selecting one omission per linked pair gives 13/19 (68.4%). The reported 13/21 (61.9%) alone cannot even identify which way this adjustment moves the percentage. Every scenario retains a majority under this rule. No treatment effect follows from counting favourable groups.

## Does a majority survive requiring more than an assumption about exposure?

[Sahin 2018](https://pubmed.ncbi.nlm.nih.gov/29239627/) illustrates why the question matters. Table 1 gives 106 women and marks global functioning. That denominator correctly describes everyone randomized across three arms in Stockholm. It cannot serve as the count receiving the technique. The primary report describes an interaction between time, treatment and severity. The favourable comparison for object-relational therapy was post hoc at lower severity. At higher severity the authors report similar functioning across treatments. The abstract does not establish the number contributing to that subgroup contrast.

As a sensitivity analysis, remove all seven entries coded Assumed, regardless of direction. Both documented pairs fall entirely within those seven. The remaining 14 entries include two that varied delivery and twelve with other measurement methods. Under the same 13-of-15 assumption as above, [Lean](Real.lean) gives the complete distribution below.

| Favourable among retained entries | Ways to select the original 13 | Majority? |
|---|---:|---|
| 6/14 (42.9%) | 28 | No |
| 7/14 (50.0%) | 56 | Tie |
| 8/14 (57.1%) | 21 | Yes |

A strict majority requires all eight starred retained entries to count as favourable. One non-favourable starred entry in that set eliminates the majority. Omitting Connolly and Schut gives 6/14. The 105 selections are logical possibilities without assigned probabilities. This analysis changes the question from including therapy packages to requiring some record of technique use. It neither certifies that all remaining studies isolated the technique nor estimates its efficacy.

## Which favourable vote needs explaining?

[Piper 1999](https://doi.org/10.1037/h0087787) is the dropout comparison, distinct from the other 1999 study in the same team. The [primary abstract](https://www.researchgate.net/publication/232595855_PREDICTION_OF_DROPPING_OUT_IN_TIME-LIMITED_INTERPRETIVE_INDIVIDUAL_PSYCHOTHERAPY) describes selecting 22 dropouts and 22 matched completers. Transference received greater attention among dropouts. That association is compatible with therapists responding to emerging difficulty. The 22/44 split was fixed by selection and cannot estimate the dropout risk. The review lists dropout as the sole starred endpoint for this entry.

To audit the headline, require a star in Table 1 and an identifiable favourable result for more transference interpretation. Keep the denominator fixed and give every unresolved row the benefit of the doubt. These exclusions apply only to eligibility for a favourable vote.

| Withhold favourable credit for | Maximum favourable rows out of 21 | Reason |
|---|---:|---|
| Piper 1999 | 14 | Association points toward dropout |
| Also Schut 2005 | 13 | Pooled exposure |
| Also Connolly 1999 | 12 | Adverse subgroup finding, no favourable contrast established in this extraction |

[Lean](Real.lean) verifies that every selection of 13 of the 15 starred rows requires at least one of these three. Even withholding only Piper caps the non-assumed subset at 7/14. With all three withheld, the ceilings are 5/14 in that subset and 10/19 after grouping the two known cohort pairs across all exposure types.

These are conditional upper bounds. The review could be counting improvement with **less** interpretation, another contrast within a mixed finding, or outcomes not marked in Table 1. The 13/21 figure cannot be read as 13 demonstrations that adding interpretation helped. A row-level coding key with the direction and comparator would resolve which rule the authors applied. Independent source adjudication remains outstanding.

## Did citing papers repeat the vote?

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/38695607/citations?format=json&pageSize=100) returned two indexed papers in this snapshot. Both cite the review alongside other sources. Neither passage repeated 62%, 13/21 or the participant total.

* [PMID 39221906](https://pmc.ncbi.nlm.nih.gov/articles/PMC11417673/), introduction, second body paragraph. The authors describe the importance generally attached to interpretation and therapeutic relationships while acknowledging limited evidence on mechanisms.
* [PMID 40698611](https://flore.unifi.it/retrieve/ae1add37-626d-4ea5-b1be-f888a6dac27d/Psychodynamic%20psychotherapists%20perceptions%20of%20change%20A%20phenomenological%20analysis.pdf), discussion, citation beside Antichi 2022. The authors describe an association with outcomes qualified by moderators and mediators.

This is a negative check on numerical propagation within two passages. Neither database coverage nor clinical uptake follows from it. The [JATS locator](../citation_context.py) found the first passage as an unlinked candidate. The body uses a dotless ı in the surname, the bibliography uses i, and no body cross-reference points to ref63. Verify candidates against the original passage. The fallback supports simple first-author and year mentions only.

Snapshot SHA-256 for the query was `36388f4129e7342d52dc5b7b4ca273358b5357ce95ad8d782d0c7e9c5a98d86f`. [PMC11417673.1 XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC11417673.1/PMC11417673.1.xml) was `c442c23e1493d0c1413683a0bdf49e892c14bfca5752671425e979f7b397e464`.

## When was the prediction on record?

| Date | Evidence |
|---|---|
| January 1993 | [NCT00423462](https://clinicaltrials.gov/study/NCT00423462) dates study start to this month. |
| June 22–25, 2005 | [SPR meeting abstract, Analysis of transference, p. 78](https://cdn.ymaws.com/www.psychotherapyresearch.org/resource/resmgr/imported/events/annualmeeting_boa/spr_boa_2005.pdf#page=78) names PFS and IIP-C as primary and GAF and SCL-90-R as secondary. It lists relationship quality, education and personality disorders as moderators. It mentions model use and does not specify the predicted direction. |
| December 2005 | The registry reports completion of follow-up. This does not date first access to post-treatment outcomes. |
| October 2006 | [The first paper](https://hewittlab.sites.olt.ubc.ca/files/2020/04/Hoglend-2006.pdf) calls relationship quality and personality disorder status a priori moderators. Education appears in the baseline table. The authors explicitly acknowledge that lower rather than higher relationship quality favoured interpretation, contrary to their hypothesis. |
| January 16, 2007 | First registry submission. The [current record](https://clinicaltrials.gov/api/v2/studies/NCT00423462) describes the higher-quality prediction. The record was updated in August 2007. We have not attributed its present wording to the first submission. |

The meeting supports continuity of the primary endpoints before follow-up ended. It does not establish selection before enrollment. Education appears only in the conference moderator list. Whether it was exploratory, tested elsewhere or omitted is unresolved. There is no basis here for alleging suppression. The [2008 follow-up](https://www.vvpt.be/files/publicaties/hoglend-et-al-2008.pdf) again describes the unexpected direction in this same cohort. It adds follow-up time without supplying independent replication.

[Lean](Real.lean) checks the chronology, list difference and compatibility of the meeting date with both early and late decisions. The hypothetical decision dates are witnesses only. The registry snapshot SHA-256 is `460a619ad117738e0fe3f9fe74e0d32d99f06d33c32564b3de6eb7371daafc9b`.
