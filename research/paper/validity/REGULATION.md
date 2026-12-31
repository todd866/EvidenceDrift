# Whose idea of recovery counts?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FREGULATION.md). Please use public evidence only.

A person might prefer treatment A for its relief of distress and B for its effects on agency or relationships. An approval trial can show that A relieves distress without resolving that choice. A second hypothesis is that regulators disadvantage treatments whose benefits are hard to express on conventional symptom scales. The first problem can arise even if everyone faces exactly the same approval test. Establishing the second requires data about unsuccessful as well as successful applications.

## A comparison within the same trial

The [59-person phase 2 comparison](https://pubmed.ncbi.nlm.nih.gov/33852780/) randomised patients with depression to psilocybin therapy or escitalopram treatment, both with psychological support. At six weeks the primary QIDS-SR-16 change differed by −2.0 points (95% CI −5.0 to 0.9). Remission on that same questionnaire was 57% versus 28%. Remission was among 16 secondary outcomes without multiplicity adjustment. The discordance can arise simply by thresholding scores. It does not require an unmeasured mental dimension. The experiment compared packages of care. Expectancy and identifying allocation remain plausible contributors.

[Six-month follow-up, Table 3A](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701471/) changes the question. Estimates below are differences in change, psilocybin minus escitalopram, from the follow-up models. These models also re-estimate week six and should not replace the original primary analysis.

| Patient report | Six-month contrast (95% interval) | Interpretation |
|---|---:|---|
| Depressive symptoms | +1.51 (−1.35 to 4.38) | Point estimate favours escitalopram, substantial uncertainty |
| Work and social impairment | −7.46 (−12.4 to −2.47) | Less reported impairment with psilocybin |
| Connectedness | +11.02 (1.25 to 20.83) | Greater reported gains with psilocybin |
| Meaning in life | +4.86 (0.67 to 9.05) | Greater reported gains with psilocybin |

Flourishing did not pass the omnibus test and is missing from Table 3A. The authors report false-discovery adjustments. The follow-up was observational, 25/30 versus 21/29 completed six months, and 37/59 received additional interventions. Work and social impairment is self-reported. Employment records, sustained autonomy and independently verified recovery cannot be inferred. These results motivate a replication with distinct endpoints. They do not establish superiority, equivalence on depression or a mechanism.

**Reporting check.** For work and social impairment, the abstract reports p below 0.001. The text reports a six-month adjusted p of 0.01 and an unadjusted p below 0.001. Table 3A gives −7.46 with SE 2.58. An ordinary two-sided normal test gives p about 0.0038 (0.00374–0.00393 allowing rounding). Under that test, rounding cannot reconcile the unadjusted claim. The three-month contrast does meet 0.001 by that calculation. A different test or transcription could explain the mismatch. The direction and conventional 5% interpretation survive. [Source XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC11701471.1/PMC11701471.1.xml) · [hash-checked extraction](psychedelic.py) · all 16 displayed contrasts. The original mixed models, imputation and multiplicity corrections were not reproduced.

## What regulatory evidence can tell us

This is a purposive comparison of public documents, selected after knowing their outcomes. We chose a direct SSRI comparator, an antipsychotic with a depression indication, a monitored dissociative, ECT, a classic psychedelic and a distinct MDMA application. Each row is tied to a specific decision or trial. These are neither comparable applications nor approval probabilities.

| Example | Evidence or decision | Limit on comparison |
|---|---|---|
| [Escitalopram, US label §14](https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/021365s041lbl.pdf#page=25) | Three eight-week adult placebo comparisons supporting efficacy in depression used MADRS. | The label summarises supporting evidence. It cannot enumerate unsuccessful development programmes. |
| [Brexpiprazole, original US label Table 11](https://www.accessdata.fda.gov/drugsatfda_docs/label/2015/205422s000lbl.pdf#page=30) | For adjunctive depression treatment, placebo-adjusted MADRS changes were −3.2 for 2 mg, −1.3 for 1 mg and −2.0 for 3 mg. The 1 mg interval included zero. | Add-on after inadequate response. Generalising this to antipsychotics for psychosis would change the target. |
| [Esketamine, 2019 FDA review](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/211243Orig1s000MedR.pdf#page=179) | The review reports positive short-term study 3002 and maintenance study 3003 alongside unsuccessful studies 3001 and 3005. [Risk management](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2019/211243Orig1s002ltr.pdf) accompanied access. | A psychoactive dissociative can gain authorisation with restrictions and mixed results. Esketamine differs pharmacologically from psilocybin. |
| [ECT, US device classification QGH](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=QGH) | The 2018 reclassification covers specified uses including severe depressive episodes in patients aged 13 or older who are treatment resistant or need a rapid response. | A legacy device subject to special controls has no directly comparable new-drug approval clock. |
| [Psilocybin dose comparison](https://pubmed.ncbi.nlm.nih.gov/36322843/) | At three weeks, 25 mg versus 1 mg gave a MADRS contrast of −6.6 (−10.2 to −2.9) in treatment-resistant depression. | A conventional measure detected benefit. This study cannot establish durability, successful masking or a cross-trial ranking. [FDA priority vouchers](https://www.fda.gov/news-events/press-announcements/fda-accelerates-action-treatments-serious-mental-illness-following-executive-order) indicate regulatory attention, not a marketing decision. |
| [Midomafetamine, FDA complete response letter, August 2024](https://download.open.fda.gov/crl/CRL_NDA215455_20240808.pdf) | The PTSD submission drew concerns about functional unblinding, expectancy, missing adverse events and durability. The letter requests further blinded follow-up and better safety ascertainment. | MDMA is an entactogen. This letter documents a specific unsuccessful submission, with a different indication and molecule from the psilocybin comparison. |

In Australia, the [TGA authorised prescriber pathway](https://www.tga.gov.au/products/unapproved-therapeutic-goods/mdma-and-psilocybine/access-pathways/access-mdma-or-psilocybine-consumers) permits supervised access by authorised psychiatrists for specific indications including treatment-resistant depression for psilocybine and PTSD for MDMA. Count special access, product registration, scheduling and reimbursement separately.

A published-study comparison would be biased. Historical audits found [31% of 74 antidepressant studies unpublished](https://pubmed.ncbi.nlm.nih.gov/18199864/) and [four unpublished antipsychotic trials](https://pubmed.ncbi.nlm.nih.gov/22448149/). These studies concern selective visibility. They cannot establish regulatory preference for either class.

## Distinguishing three kinds of complexity

1. **Brain dynamics.** [Acute MEG data](https://www.nature.com/articles/srep46421) show increased signal diversity under psilocybin, LSD and ketamine. A more diverse time series could also reflect noise. It cannot by itself establish greater agency, therapeutic benefit or durable flexibility. We have no basis here to classify SSRIs, antipsychotics or ECT as uniformly reducing neural complexity.
2. **Measurement.** A summary S of a patient trajectory X can support a decision if trajectories with the same S preserve the ranking of the available actions under relevant preferences. A single reversal within that set disproves sufficiency for that decision. Multiple questionnaires can still omit the decisive variable. [The stroke example](STROKE_MOOD.md) proves a related failure from aggregate counts. The psilocybin arm averages do not identify individual reversals.
3. **Agency.** Reducing disabling agitation or intrusive experiences may expand a person's choices. Acquiring more possible mental states may instead be frightening or destabilising. Ask who chose the goal, who gains from the change, whether the patient can revisit it, and what it costs to decline or stop. Track patient-selected functioning, adverse experiences, memory, withdrawal, coercion and caregiver burden separately. A quiet ward is a service outcome. It cannot establish patient recovery.

## How to test preferential approval

Freeze jurisdiction, indication, treatment line, era and unit of analysis before counting. Enrol programmes at first registered late-stage trial and separately at first submitted indication. Include discontinued and never-submitted programmes where observable, pending reviews as censored, resubmissions linked to originals, and dates for public disclosure. Public letters alone miss undisclosed submissions. Estimate submission and first-cycle decision probabilities separately. Keep device pathways outside drug denominators.

With outcomes masked, code endpoint breadth, independent functional evidence, blinding checks, expectancy, durability, adverse-event capture, comparator, support intensity, prior treatments and concurrent care. Have a second reviewer distinguish concerns documented by the regulator from inferred reasons. Compare decisions within matched strata where there is overlap. Report unmatched counts, unadjusted differences and sensitivity to unobserved failures. A residual class difference would still leave confounding. Evidence for a complexity mechanism additionally requires measuring that property independently of drug class and showing that endpoint mismatch mediates the difference. No such rate or mechanism is established here.

[Systemic ethics](SYSTEM_ETHICS.md) considers how third-party safety, the cost of compulsion and the allocation of practical freedom change the decision.
