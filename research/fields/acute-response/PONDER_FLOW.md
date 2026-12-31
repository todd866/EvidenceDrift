# Did more mothers benefit from prevention than treatment?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPONDER_FLOW.md). Please use public evidence only.

The [PoNDER prevention paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3042795/) and [original trial](https://www.bmj.com/content/338/bmj.a3045) give the transitions missing from the [Canadian telephone study](POST_PEER.md). This is a separate English trial of training health visitors, with practices randomised before the six-week screen. The intervention included assessment, communication, supervision and the capacity to offer psychological sessions. It cannot fill in the Canadian data.

## A real signal in both strata

At six months, counting Edinburgh Postnatal Depression Scale (EPDS) scores ≥12, one point lower than the Canadian cut-off, the published counts give

| Six-week screen | Usual care | Trained practice | Usual minus trained | Net equivalents in trained sample |
|---|---:|---:|---:|---:|
| Negative | 83/767 | 113/1474 | 3.16 percentage points | 46.51 |
| Positive | 67/147 | 93/271 | 11.26 percentage points | 30.52 |

The rows reconstruct 150/914 and 206/1745. They separate crossing the threshold from remaining above it at the next observation. Episodes between observations, previous illness and clinical diagnoses are separate questions. Six-week status follows practice allocation. Earlier effects of the programme or differential response could change who enters each stratum.

For initially negative women, 2241 of 2824 supplied both scores. The published adjusted odds ratio is 0.71 (95% CI 0.53–0.97). With multiple imputation (2786 women) it is 0.76 (0.56–1.03). The direction holds, the precision is limited. Our arithmetic does not replace cluster-adjusted inference.

## What does a beneficiary count mean?

The discussion reports 46 women benefiting in prevention and 31 in treatment. Multiplying each crude risk difference by the number observed in trained practices approximates these figures. This is useful for estimating net service demand if the contrasts transfer. The ranking also depends on how many people enter each group.

Even granting the observed risks as exact causal margins, the net reduction equals the proportion helped minus the proportion pushed the other way across the threshold. Two examples preserve the same margins.

* If nobody crosses adversely because of the programme, gross and net benefits coincide. Prevention ranks first by total number.
* Keep that assumption for prevention. In treatment, let 25% be positive under either policy. Then 20.58% would be positive under usual care alone and 9.32% under training alone. Scaled to 271 women, about 56 benefit and 25 move adversely. Treatment ranks first by total helped, with the same net reduction.

These are possible joint outcomes, not evidence that training caused harm. [Lean](PonderFlow.lean) verifies the reversal with risks rounded to one per 10,000. [Python](ponder_flow.py) checks the exact empirical fractions. Neither identifies individual beneficiaries.

## Where could the effect come from?

The authors say about 1% of initially negative intervention women completed at least one formal session. To explain the entire crude 46.51 net equivalents by direct session effects alone would require at least 47 recipients among 1474, even assuming every recipient avoided a positive screen because of attendance. At 1% that channel alone falls short. This is a check on the point estimate conditional on comparable denominators, without allowing for sampling error, selection or spillovers.

The authors themselves propose changes in ordinary care. They also report a randomised comparison within trained practices of face-to-face assessment versus postal screening alone. At six months the mean EPDS difference favoured face-to-face assessment by 0.68 points (unadjusted p=.002, adjusted p=.054). For threshold status the adjusted p was .301. The experiment leaves the mechanism open. Replication should record what changed in ordinary visits, including who initiated discussion, whether help was wanted and what happened after disclosure.

## How long did it last?

At 12 months, 48/499 versus 65/951 initially negative women screened positive. The adjusted OR was 0.74 (0.48–1.14), or 0.89 (0.62–1.28) after imputation. Follow-up duration was limited by funding and recruitment timing.

The discussion extends the finding through 18 months. The paper's Methods and [full trial report](https://njl-admin.nihr.ac.uk/document/download/2001743#page=84) establish that EPDS stopped at 12 months. Other mental health outcomes continued. A non-significant group-by-time interaction cannot establish unchanged benefit or recover an unmeasured endpoint. An evidence system should attach follow-up time to each measure separately.

Related audit of parenting distress in this trial

[What did the economic evaluation count as a saving?](PONDER_COST.md)
