# When did keeping age change the antidepressant warning?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAGE_MARGINS.md). Please use public evidence only.

The [FDA analysis published in BMJ](https://pmc.ncbi.nlm.nih.gov/articles/PMC2725270/) used participant data from 372 placebo-controlled trials across indications. For psychiatric indications the overall estimate favoured antidepressants on the combined outcome of suicidal ideation or worse, with an interval reaching zero. The estimate for people under 25 pointed the other way. This is a documented interaction in an existing analysis. Our contribution is to check what disappears when those data are compressed.

## From individual reports to a warning

Tables 4 and 6 give these drug-minus-placebo risk differences per 1,000 people. The published models account for trial. Raw proportions do not.

| Psychiatric indications | Active events/N | Placebo events/N | Crude | Published (95% CI) |
|---|---:|---:|---:|---:|
| All | 314/50,043 | 197/27,164 | −0.98 | −1.28 (−2.57 to 0.00) |
| Under 25 | 64/4,780 | 21/2,621 | +5.38 | +5.34 (+0.61 to +10.1) |
| 25–64 | 238/41,331 | 152/22,126 | −1.11 | −1.48 (−2.84 to −0.11) |
| 65 and over | 12/3,907 | 24/2,397 | −6.94 | −6.34 (−10.8 to −1.91) |

Table 7 explicitly tests the difference between under 25 and 25 or older. The estimated contrast is +6.19 per 1,000 (95% CI +1.76 to +10.6, p = 0.006). The corresponding interaction on the odds scale has p = 0.004. These are separate model estimates. The under-25 odds ratio alone has a confidence interval including one.

The analysis went to the advisory committee in December 2006. A [2007 FDA label, Table 1](https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/020358s043lbl.pdf#page=7) reports five extra cases per 1,000 at 18–24, one fewer at 25–64 and six fewer at 65 or older. The journal article appeared in 2009. The regulatory analysis preceded publication. The label's adult age band and the article's under-25 category need not contain identical participants.

[NICE NG222 §1.4.22](https://www.nice.org.uk/guidance/ng222/resources/depression-in-adults-treatment-and-management-pdf-66143832307909#page=22) calls for review after one week following initiation or a dose increase for ages 18 through 25 or increased suicide risk. This is a separate policy example. A person aged 25 falls on different sides of those two age rules. Neither the trial groups nor the continuous age analysis establishes a sudden biological transition on a birthday.

The endpoint includes thoughts and behaviour. It cannot establish the effect on suicide deaths. These are short-term data across drugs and psychiatric indications. In major depression alone the under-25 risk difference interval spans zero (Table 9).

## What would survive if the age-by-treatment link vanished?

Keep every displayed broad age-by-arm denominator, each arm's overall event totals, and each age band's total event counts across arms. Even retain separate counts for ideation alone and behaviour in those margins. For a synthetic alternative, reassign six ideation-only events and five behaviour events from active to placebo among the young, and the same numbers from placebo to active among the old. All other groups stay fixed. The combined crude contrasts become **−1.12** and **+0.46** per 1,000 respectively. Both directions reverse.

This constructed table contradicts the observed joint counts by design. It proves that the reduced summaries do not identify the signs. It says nothing about miscoding, likelihood, individual treatment effects or the stability of the fitted trial-stratified model. [Lean](AgeMargins.lean) checks that ten exchanges suffice for the younger sign and eleven are necessary and sufficient to reverse both along this path, for feasible integer exchanges.

## A denominator check that does not overturn the result

In Table 6 the 25–64 and 65+ rows fall short of the 25+ row by 25 active and 20 placebo participants. The two oldest subgroups fall short of the 65+ placebo row by 12. All corresponding event totals reconcile. The same denominators recur for all three endpoints. They are not three independent discrepancies. We cannot distinguish analysis-set differences from reporting errors here.

[Python](age_margins.py) reads hash-pinned XML, checks the three partitions and synthetic margins, and varies the older denominators over 3,907–3,932 active and 2,385–2,417 placebo with events fixed. The older crude direction never changes. We did not refit individual trial models. Two AI systems checked the counts and younger threshold. No human verification of this audit recorded.
