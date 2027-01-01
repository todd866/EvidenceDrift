# Who was the school programme tested on?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRAPCHAIN.md). Please use public evidence only.

An evidence system that takes the sample fields in the [California Evidence-Based Clearinghouse RAP-A entry](https://www.cebc4cw.org/program/resourceful-adolescent-program-adolescent-rap-a/) literally could describe two trials as recruiting adolescents already experiencing elevated symptoms. In Mauritius, no symptom threshold governed recruitment. In the UK, risk defined the primary analysis population within a programme delivered to whole year groups. The clearinghouse does preserve the disappointing depression follow-up results in both study summaries.

## Mauritius — timing and priorities

The [trial registration](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?id=82641) includes consenting students in years 7 and 9 at two schools. It lists self-reported depressive symptoms as primary and coping and self-esteem as secondary, with six-month assessment for both. The [paper](https://doi.org/10.1111/j.1475-3588.2010.00584.x) reports all three. The depression difference faded, while coping and self-esteem differences persisted. The [replay](RAPFOLLOW.md) quantifies those contrasts.

The register gives 11 August 2003 as anticipated first enrolment, leaving actual dates blank. The [Cochrane study characteristics](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/) date the work to 2003–04. Registration on 17 March 2008 therefore documents a retrospective hierarchy. It cannot independently establish priorities before results were known. We found no basis here for alleging a switched primary outcome.

## UK — five different denominators

The clearinghouse gives 66 schools in its location field, 5,030 participants and a description of high-risk adolescents with depression. The [BMJ trial report](https://www.bmj.com/content/345/bmj.e6058) and [longer HTA report](https://doi.org/10.3310/hta17470) concern the same experiment.

| Stage | Count | Interpretation |
|---|---:|---|
| Schools invited → participating | 66 → 8 | Recruitment reach |
| Year groups randomized | 28 | Unit of allocation |
| Eligible pupils → consented | 5,503 → 5,030 | Universal delivery population |
| Screened high risk | 1,064 | Score ≥5 on two occasions about two weeks apart |
| High-risk pupils with 12-month outcome | 846 | 296/392 intervention, 308/374 attention control, 242/298 usual provision |

The screen did not establish clinical depression. The 846 represent 79.5% of the high-risk group. Dividing by 5,030 would instead give 16.8%, mixing eligibility for the primary analysis with attrition. The [checker](rapchain.py) verifies these counts against the BMJ XML. The website comparisons are manual.

At 12 months the adjusted intervention difference on the short mood and feelings questionnaire was −0.63 [−1.85, 0.58] versus attention control and +0.97 [−0.20, 2.15] versus usual provision. Neither established superiority. The intervention was a UK adaptation delivered by external facilitators. Its results cannot be directly substituted for the teacher-delivered Mauritius comparison with a waitlist.

## Which claim survives a programme-level summary?

The [programme evidence page](https://www.rapwellbeing.com/evidence) acknowledges attenuation in Mauritius. Its featured RAP-A trial summaries did not include the UK trial when checked. The clearinghouse includes the UK null result. Its [rating criteria](https://www.cebc4cw.org/ratings/scientific-rating-scale/) apply across eligible outcomes. A programme rating alone does not establish sustained depression prevention.

Even the [New Zealand placebo comparison](https://pubmed.ncbi.nlm.nih.gov/15100560/) distinguishes an immediate benefit from a difference averaged across time through 18 months on one of two scales. That average cannot identify an effect at month 18. A defensible evidence record keeps setting, eligibility, allocation, analyzed subgroup, comparator, instrument and time contrast separate. The examples show where a summary can mislead. They do not establish why a source selected particular trials or how a clinician used it.
