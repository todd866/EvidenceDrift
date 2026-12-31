# Did people who recovered receive the AI's choices?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Faidme%2FREADME.md). Please use public evidence only.

The [journal abstract](https://doi.org/10.4088/JCP.24m15634) reports 12 remissions
in the active arm and none in the control arm. Both groups had questionnaire data
and guideline training. Access to the treatment algorithm and AI came together.
The [preprint](https://www.researchsquare.com/article/rs-4587945/v1) gives
12/42 versus 0/19. Two-sided patient Fisher p = 0.01186, which reproduces .012.
All details below use the preprint version. The final journal supplement was
unavailable for comparison.

## A direct test of a strong interpretation

The [supplement](https://assets-eu.researchsquare.com/files/rs-4587945/v1/7e196e48f99b9f5c6af8e553.docx)
compares people who ever received one of the algorithm's top three treatments
with people who did not, subject to the authors' coding of augmentation.
Within the active arm, among 38 patients with recoverable predictions,
4/16 versus 7/22 remitted. This accounts for 11 of 12 active remitters.
**Even giving the remaining remitter a match, at most 5 of 12 matched.**
A majority of observed active remissions cannot be described as occurring
on a care path that included a top-three choice under this definition.

This is a count, not attribution. Matching was not randomized. Patients
who struggled could have tried more treatments. A ranking can also guide
avoidance, monitoring or discussion. The authors themselves question the
selection mechanism. To isolate it, randomize display of the ranking on top
of identical longitudinal management and measure subsequent treatment paths.

## Where the unit of analysis matters

The [analysis plan](https://assets-eu.researchsquare.com/files/rs-4587945/v1/527225be51ecf7eab766c104.pdf)
§8.2.1 documents switching from regression to Fisher after observing zero
control remitters. The preprint reports 50 clinicians recruited, 47 cleared,
and 16 active and 11 control clinicians recruiting patients. Assignment used
blocks. The individual Fisher calculation ignores which patients shared a
clinician. The supplement reports a clinician-adjusted continuous MADRS
estimate of −6.1 (model 95% CI −13.6 to 1.4). It addresses a different endpoint.

[Lean](Real.lean) fixes illustrative active caseloads at ten threes and six
twos, control at eight twos and three ones. Twelve remissions can be packed
under four clinicians or spread over twelve. Under a simple uniform draw of
16 of 27 clinicians, the one-sided probability of capturing every clinician
with remissions is C(16,k)/C(27,k) for k such clinicians. This gives 0.1037
or 0.000105. These are **benchmarks only**. Original blocks, recruitment after
assignment, clinician links and the full randomized set matter. Neither
number is a corrected trial p-value.

## The sensitivity counts do not reconcile

Figure 1, page 26, shows 42 active patients analyzed, 36 at visit five and
32 with the final MADRS. Supplement §1.1 moves from 8 to 19 remitters by
changing the missing outcome assumption. Holding the observed outcomes
fixed requires 11 missing and 31 observed, versus 10 missing ratings or
6 missed visits. Controls reconcile (19 analyzed, 18 rated, 0 to 1).
The stated active 13.1% fits 8/61 across both arms, while 8/42 is 19.0%.
A further exclusion or a different analysis population could resolve the
discrepancy. The main exit endpoint allows early exits and is distinct.

Source SHA256 for the Research Square v1 PDF, supplement and SAP respectively

    5bb6fda8d60f71a7198a4455968bf35cb6eca94e472f58b3f59e62bf98c6a3c4
    1205ce1d701949b359dd4d6ad337cd35dbeb299b5b73cd0505f72a773ef2e743
    2d409d9309cd9c5291f25e173a3a430bcb06a7ba2def42f2149e3fd3e9f67f5d
