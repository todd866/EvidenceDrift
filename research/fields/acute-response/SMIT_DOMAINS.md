# Did the trials measure a return to ordinary activities?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSMIT_DOMAINS.md). Please use public evidence only.

[Smit et al., Appendices B and C](https://pmc-oa-opendata.s3.amazonaws.com/PMC10476060.1/S0033291722002422sup001.docx) define functional recovery through work, social roles, daily tasks and independent living. Their extraction rule favours broad instruments, explicitly preferring quality of life over social support. That is a substantive choice about which aspects of recovery stand for the others.

Of the 25 post-test comparisons in the [reconstructed functional forest](SMIT.md), the release labels 16 quality of life, three loneliness, three social support, two functioning and one social functioning. The last three functioning measures are LSP, GAF and two SF-36 items. None of the selected endpoint labels identifies return to work or independent housing as a discrete outcome. Individual instruments may contain relevant items. Trials could and did collect other measures.

| Selected rows | All comparisons, g (95% CI) | Serious mental illness, g (95% CI) |
|---|---|---|
| Broad |25, 0.080 (−0.020, 0.179)|18, 0.085 (−0.033, 0.202)|
| Quality of life |16, 0.081 (−0.053, 0.215)|13, 0.071 (−0.088, 0.229)|
| Remaining rows |9, 0.076 (−0.115, 0.267)|5, 0.120 (−0.115, 0.355)|
| Functioning and social functioning only |3, 0.286 (−0.025, 0.597)|same three|
| Broad excluding Salzer |24, 0.061 (−0.012, 0.135)|17, 0.056 (−0.025, 0.138)|

[Python](smit_domains.py) uses REML and Hartung–Knapp t intervals. This exploratory restriction changes the studies as well as the measures. It cannot establish that selecting another instrument caused the difference. The three-row subset falls below the review's five-trial rule for secondary pooling. Its interval is particularly fragile. These are partitions of selected broad endpoint rows. The paper separately pools additional measures. Its [Table 3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=7) calls the 15-comparison estimate social support while the [results](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=6) call it social functioning. The selected rows alone cannot settle which instruments entered those 15 comparisons.

## A trial with both measurements

[Salzer et al.](https://pubmed.ncbi.nlm.nih.gov/27618460/) measured participation as well as quality of life. [Table 2 and results](https://www.academia.edu/142945559/Effectiveness_of_peer_delivered_Center_for_Independent_Living_supports_for_individuals_with_psychiatric_disabilities_A_randomized_controlled_trial) give six-month participation means of 86.68 and 85.72, a gap of 0.96. At twelve months the gap was 21.94 (post hoc p = .03, omnibus interaction p = .13). The intervention mean was close to baseline while the control mean fell. The review selected six-month quality of life. Substituting the favourable late contrast would change both endpoint and time.

The questionnaire counts participation over 26 areas during 30 days. One day can contribute to several areas. [Lean](SmitDomains.lean) exhibits two calendars with identical summed activity and different numbers of days active. Even the closer endpoint cannot distinguish sustained engagement from concentration into occasional bursts.

## A check on the scale of the reported uncertainty

Table 2 identifies least-squares means and labels parenthetical dispersions SD. The twelve-month participation contrast has a published SE of 9.83. Combining the two parenthetical numbers as independent SEs gives √(6.81² + 7.09²) = 9.83078. Lean checks that, allowing rounding, no ordinary independent raw-mean calculation using them as SDs with at least two observations per arm yields this SE. Model-based contrasts can have different variances and covariance. This is evidence to check the labels against model output, without establishing the meaning of every cell.

The distinction matters for two other rows. Treating the six-month quality-of-life and personal recovery numbers as ordinary SEs and multiplying by the square roots of nominal arm sizes changes g from 0.821 to 0.117 and 0.943 to 0.134 respectively. These are scale sensitivities only. Adjusted SEs cannot generally recover sample SDs this way. The [pooled sensitivity](SMIT.md) leaves the broad functional result uncertain.
