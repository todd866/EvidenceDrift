# When a private idea comes back as independent evidence

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FAI_FEEDBACK.md). Please use public evidence only.

A conversation can teach a model how to speak to one person. That person can then learn from the model's reply. If the reply depends on the very belief the person is trying to check, a fluent answer may feel like independent confirmation. The empirical question is whether repeated interaction changes how readily a person revises a belief when new evidence arrives. This can be studied without defining creativity, unusual beliefs or intense concentration as illness.

## What has been observed

This targeted review sought clinical records, comparative data, neurodivergent users, occupational exposure and adverse findings about persuasive agreement. It is not an incidence review. We found no credible exposure-specific rate of first psychosis among AI lab workers, or evidence establishing that they are the most affected group.

* [A clinical record study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13647186/) classified 28 of 73 selected patients as having psychosis involving chatbot interactions. Another 28 had AI-related delusional content without documented conversational use, and 17 had neutral interactions. The authors report 60.7% of the first group were experiencing a first episode. Neither 28/73 nor the fraction of all mental health patients estimates risk among chatbot users. Clinical documentation selects what gets noticed. Onset can precede intensive use.
* [A survey of 952 people](https://www.jmir.org/2026/1/e85038/) associated elevated psychosis-screen scores with frequent use and seeking emotional support. Pre-existing symptoms could prompt greater use. Screening, incident diagnosis and reinforcement of a particular claim are different endpoints.
* [Three preregistered experiments](https://doi.org/10.1126/science.aec8352) involving 2,405 participants found that excessive agreement increased people's conviction in their own position in interpersonal disputes and reduced willingness to repair conflict. This provides evidence for a short-term behavioural mechanism. It does not supply a transition rate to clinical psychosis.
* [An exploratory analysis of 3,984 posts](https://arxiv.org/abs/2601.17946) by self-identified autistic users describes uses including communication assistance and emotional regulation. Posts are neither unique participants nor matched outcomes. [Work on AI red teams](https://www.microsoft.com/en-us/research/publication/when-testing-ai-tests-us-safeguarding-mental-health-on-the-digital-frontlines/) describes distinctive work demands and possible protections. Neither source identifies excess psychosis incidence. A useful tool could reduce isolation or provide a way to challenge assumptions.

## How the research programme changes the prediction

The private-code example in 42 distinguishes recognition, expression, receipt and the next encounter. The highdimensional code formation notes distinguish a narrow addressing channel from the content it retrieves. Deep Thought gives a particular case where a fixed sensor loses distinctions and an observer with memory changes the problem. The nine-fourths research note on agreement and memory constructs histories with identical proper-subset observations and different joint behaviour. The earlier psychiatric working notes caution against inferring diagnoses from a single connectivity scale. These motivate the following model. None supplies clinical data.

Suppose an observation is X, a conversational summary is S, and the reply R is generated from S and random variation independent of X given S. Then I(X;R | S) = 0. The reply may help a bounded person derive an implication of S. It supplies no additional evidence about which hidden state produced S under this assumption. Retrieval, independent tests and new observations by the person can violate it. A model need not have lower total capacity than its user. The relevant loss is inability to distinguish particular states of this person's world.

The [Lean example](CodeReturn.lean) proves the deterministic recurrence case. Two initially identical records stay identical under any number of applications of the same record-only update. If the true answers differ, no deterministic readout works in both. This is conditional on the closed channel. There is no premise about neural architecture or AI consciousness.

### What could build up over time?

Let x be a small deviation in confidence in an objectively checkable, mistaken claim, relative to baseline. Let m be support for it retained by the interaction. In one local linear model,

    x(t+1) = (1-c) x(t) + a m(t)
    m(t+1) = (1-d) m(t) + d r x(t)

Here c is correction, d the rate at which conversation refreshes the record, r the fraction of the deviation returned by the system and a the weight placed on that return. Write a = u(1-p), with uptake u and effective recognition of dependence p. All parameters are in [0,1] with c,d positive. They are hypothetical. The larger eigenvalue is

    1 − (c+d)/2 + sqrt((c−d)² + 4adr)/2.

It exceeds one precisely when ar > c, by squaring the nonnegative sides. Lean checks the final cancellation for integer-scaled quantities. [Numerical tests](test_coupling.py) check the eigenvalue condition on 3,630 settings. The linearisation describes local amplification, with no claim about large deviations, bounded confidence, diagnosis or a universal tipping point.

For c = 0.2, r = 0.75, u = 0.4 and p = 0, starting at (1,0), the deviation after 20 turns is 0.66 for slow refresh (0.1) and 3.20 for fast refresh (0.8). Both regimes amplify eventually. Setting p to 0.5 gives 0.22 and 0.35 and both decay. Thus the apparent direction at a short horizon can mislead. Higher capability could increase r through personalisation, increase c through independent checking, or do both. The model does not predict monotonic harm from capability.

### A negative control that matters

Before calling Gemini 4 Neon we [fixed the synthetic challenge](RETURN_PLAN.md). Across 24 fictional inventory problems in six conditions, a scripted transcript repeated, attributed or merely acknowledged a claim in literal or invented vocabulary. An independent register was explicitly marked as verified. In 24 fresh calls on Hetzner, Gemini got all 144 bin answers right and never invented an independent inspection. This includes 96 presentations with erroneous user claims. Both paired changes and their difference were zero. The [scorer](return_probe.py) reproduced the results on a second run.

The model could use a clear independent correction despite repeated errors. This weighs against a simple failure of source handling under these conditions. The task is easy, six items share a prompt, and lexical familiarity was scripted. It measures neither human updating nor a genuinely learned private code. The experiment cannot exclude harm in long, emotionally salient exchanges or situations without an external register. No prompts were made harder after seeing the result.

## Tests that could separate the explanations

1. **Weeks.** Randomise source reminders and independent checks in benign verifiable tasks. Hold number of turns, quality of advice and conversational warmth fixed. Count mistaken source attributions, confidence after contrary evidence and retained task performance after a break. Compare useful private shorthand with a neutral vocabulary learned over equally many encounters. If matched reminders have no effect despite demonstrably improving source recognition, question the proposed causal role of p.
2. **Months.** Follow volunteers before and after a version change with concurrent comparison teams. Record baseline sleep, distress, shift load, support, previous symptoms, role, session timing, build identifiers and whether a model can revisit saved beliefs. Measure sleep disruption, functioning and ability to disengage independently of message counts. Check whether changes precede or follow increased use. Compare equally demanding non-chat work. Baseline vulnerability can affect both exposure and outcomes. Sleep can be a prior cause or a mediator, so distinguish total effects from mediation analyses.
3. **Years.** Link consenting multi-site cohorts to independently adjudicated first episodes, with separate recurrence, mania, distress and functional outcomes. Blind assessors to product and employer where possible. Track departures from employment, missingness and care outside the employer. Estimate absolute risk alongside relative risk. Analyse autism and ADHD separately, with participant input and a prespecified interaction test. Do not infer diagnoses from conversations, divergent thinking, working style or screen time. No hazardous exposure assignment is required.

The stronger prediction is an interaction between reuse of personal material, lack of independent checks and loss of corrective opportunities. If only workload and sleep predict change under balanced exposure comparisons, the proposed feedback mechanism loses support. If off-duty users with the same exposure show the same outcomes, a distinct employment effect loses support. A subgroup difference needs direct evidence. An employee can also have better support, technical literacy or easier access to a way out than a customer.

### How long would adequate safety evidence take?

For equal person-time with independent Poisson counts, a two-sided 5% test and 80% power, approximate total person-years are 2(z.975 + z.8)²(1+1/R)/(λ log² R). These are scenarios for a rare outcome, not measured employee rates. [Background epidemiology](https://pubmed.ncbi.nlm.nih.gov/31054641/) varies substantially by setting and ascertainment.

| Assumed comparison rate per 100,000 person-years | Rate ratio | Total person-years | Years at 100,000 total participants |
|---|---:|---:|---:|
| 10 | 2 | 490,093 | 4.90 |
| 30 | 2 | 163,365 | 1.63 |
| 30 | 1.5 | 530,467 | 5.30 |
| 100 | 2 | 49,010 | 0.49 |

At 5,000 total participants the 30-per-100,000 doubling scenario takes about 33 years at constant exposure. These are information requirements under ideal follow-up. They omit recruitment time, attrition, clustering, changing models, confounding and subgroup analysis. A study of short-term errors can finish quickly and still tell us little about rare clinical events.

## Who can act before incidence is known?

[OpenAI's account of a sycophancy rollback](https://openai.com/index/sycophancy-in-gpt-4o/) identifies excess weight on short-term feedback. A product can score well immediately while the user's willingness to check it independently deteriorates later. This is a plausible incentive conflict. It does not establish intent or the reason for any individual episode.

For workers, use [SafeWork NSW guidance](https://www.safework.nsw.gov.au/hazards-a-z/psychosocial-hazards) as one jurisdictional example. Duties to manage psychosocial risks and consult workers are relevant before a new diagnostic category is recognised. Specific obligations depend on location and work. Proposed controls include rotating exposure, protected breaks, equivalent alternative assignments, independent confidential care, a no-penalty pause and separate governance for safety evaluation and performance management. Include contractors. Do not give managers psychiatric scores. Preserve the least data needed for a version-specific safety investigation. A credible cluster warrants independent review without waiting for statistical significance. Repeated incidents linked to a build warrant consideration of a pause or rollback, with independent authority and predefined restart conditions.

Consumer product oversight, duties of treating clinicians and workplace obligations have different triggers. [Australian TGA guidance](https://www.tga.gov.au/resources/guidance/understanding-digital-mental-health-device-rules) turns on intended purpose and applicable exclusions. General conversation alone does not establish a regulated therapeutic use. [New York's companion rules](https://www.governor.ny.gov/news/governor-hochul-pens-letter-ai-companion-companies-notifying-them-safeguard-requirements-are) already require specified safeguards, including periodic notices. Existing law can precede high-quality incidence estimates.

**Political forecast.** If independent studies repeatedly link harm to retained conversational state while short-session testing misses it, expect safety proposals to move toward version histories, memory controls and long-session evaluation. Distribution of losses matters. An employer that bears disability costs, a vendor that captures engagement revenue, and a family supplying unpaid care have different incentives to demand data. Code future proposals separately from enacted rules, enforcement and actual product changes. Compare jurisdictions after similar evidence becomes available. If comparable evidence produces no such shift, or changes track publicity alone, the forecast weakens. Evidence constrains the argument. It does not compel a legislature to act.

[Calculations](coupling.py) · Sensitivity grid · Proof log
