# Does a psychiatric alert change care?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FALERT_PATH.md). Please use public evidence only.

The strongest direct evidence here concerns what clinicians record. The evidence for a change in patient outcomes comes from a different intervention with a weaker causal design. A hospital cannot multiply the success rates below to estimate how many patients a new classifier would help.

## What each system changed

1. **Reading the record.** A [German classifier](NOTE_CHECK.md) recovers a label from a psychiatrist's admission text. A successful match establishes agreement with clinician interpretation. It supplies no independent test of whether that interpretation was right.
2. **Getting attention.** A [US randomized trial](https://pubmed.ncbi.nlm.nih.gov/39752160/) compared an interruptive alert with a passive one in 596 encounters involving 561 patients. Both arms had decision support. It tests presentation, not the value of having the underlying risk model.
3. **Organising a service.** The [REACH VET evaluation](https://pubmed.ncbi.nlm.nih.gov/34661661/) included 173,313 people across comparison groups. Of these, 40,816 qualified for the programme. The VA used predicted risk to focus care coordination. The adjusted triple difference was +0.08 for new safety plans and −0.05 for recorded attempts. A separate six-month mortality analysis found no clear difference in suicide deaths (difference in differences +0.0007, 95% interval −0.0006 to +0.0019). Programme eligibility was not randomly assigned. Changes in ascertainment or different underlying trends could affect estimates. The data do not isolate the algorithm's contribution.

These are three distinct systems. There is no demonstrated handoff from the first study into the other two. The [earlier report](https://pubmed.ncbi.nlm.nih.gov/38562678/) and [journal report](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2828654) of the alert trial share the same 596 encounters and arm counts. Count the experiment once.

## Where did the extra screening decisions go?

| Recorded outcome | Interruptive | Passive | Crude difference per 100 encounters |
|---|---:|---:|---:|
| Decision to screen | 121/289 | 12/307 | +37.96 |
| Assessment documented | 63/289 | 11/307 | +18.22 |
| Decision without documented assessment | 58/289 | 1/307 | +19.74 |

The [trial results](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2828654) explicitly describe this gap. The adjusted odds ratio of 17.70 is for decisions. Documentation accounts for about 48% of the crude between-arm difference in decisions. This is a ratio of differences, not the fraction of newly prompted individuals who completed an assessment. Comparing 63/121 with 11/12 conditions on a decision affected by the alert. The trial reports no documented episodes of ideation or attempts in either arm. Missing documentation cannot distinguish an unrecorded conversation from an action never taken.

## What would establish a sound basis for practice?

For each eligible encounter, preserve what was knowable before the alert, whether someone saw it, the patient's account of the conversation, what was offered, who accepted responsibility and what follow-up occurred. Sample unflagged encounters too. A system can improve documentation while losing time for care elsewhere. Measure displaced work and patient experience alongside independent follow-up for harms. Compare the full programme with a credible alternative given the same staffing budget.

The [NICE self-harm guideline, section 1.6](https://www.nice.org.uk/guidance/ng225/chapter/Recommendations#risk-assessment-tools-and-scales) advises against using risk scales to predict future suicide or decide treatment access or discharge after self-harm. A prompt to start a conversation and a rule that closes access to care are different uses of a score. Neither US study demonstrates that the other use is safe.
