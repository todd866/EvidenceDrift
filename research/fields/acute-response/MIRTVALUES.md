# What does a depression score miss about work?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRTVALUES.md). Please use public evidence only.

At least **69 of 511 respondents (13.5%)** named trouble concentrating among the symptoms most disruptive to work without naming depressed mood. In [PIVOT, supplementary figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7434060.1/jopm_v11i2e11167_app2.pdf), 180 selected concentration and 111 selected depressed mood. Even if all 111 also selected concentration, 69 remain. [Section 6, question 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7434060.1/jopm_v11i2e11167_app1.pdf#page=7) allowed up to three answers. Those 69 could still have felt depressed.

## Can a trial synthesis answer their question?

In the [mirtazapine analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576391/), the day 42 mixed-model estimates against SSRIs favour mirtazapine on the Hamilton total (−0.7118 points) and SSRIs on depressed mood (+0.1289). The [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx) gives 17 item estimates and two sums for that comparison. None isolates concentration at work. [Hamilton item 8](https://www.apa.org/depression-guideline/hamilton-rating-scale.pdf) includes concentration alongside slowing of thought, speech and movement. Its estimate (+0.04262) cannot separate them. Item 7 covers work and activities more broadly.

A clinician asking which drug better restores concentration on the job gets no ranking from these estimates. The two studies involve different people. The survey supplies a question worth asking, without supplying treatment weights or the frequency of that question in the trials.

## Can we reconstruct what patients were asked?

[Chiauzzi et al., study 2](https://jopm.jmir.org/2019/2/e11167/) report 378 of 501 rated cognitive relief very important, while 46 of 501 gave clearer thinking first priority in medication selection. At least 332 of the 378 therefore have no recorded first choice of clearer thinking. They could value several outcomes. The figures do not conflict.

There is a problem checking that interpretation. The [deposited questionnaire, pages 9–10](https://pmc-oa-opendata.s3.amazonaws.com/PMC7434060.1/jopm_v11i2e11167_app1.pdf#page=9) goes from section 7 to section 9. It asks about medication history, satisfaction and reasons for considering a switch, allowing multiple reasons. I could locate neither the importance ratings nor a single main medication priority there. A missing module or different survey version could explain this. The administered form and coding rules would resolve it. I could not independently compare a separate publisher copy.

If the same 501 answered both importance questions, 454 emotional and 378 cognitive endorsements imply **331–378** rated both very important. Allow different sets of 501 among the 525 analysed and the lower bound falls to **307**. Neither bound establishes how much cognitive improvement someone would trade for mood improvement.

PatientsLikeMe invited 3,400 members reporting major depression. The analysis included 525 who completed at least half. Takeda and Lundbeck funded the research, including design, analysis and publication decisions. These are bounds on reported responses in a selected sample. Funding alone cannot explain the questionnaire gap.

[Reproduction code](mirtvalues.py) checks four source hashes, form text, count bounds and workbook rows. The figure counts were read manually. Phrase checks alone cannot establish what respondents saw.
