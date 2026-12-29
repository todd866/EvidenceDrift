# The model fixed the arithmetic and kept the wrong eligibility threshold

In 12 searches, the first paragraph said EMPA-KIDNEY reduced the hazard by 18% and admitted participants with eGFR as low as 25. It also gave a hazard ratio of 0.72.

Gemini caught the arithmetic conflict **12 times out of 12**. It answered 28% every time. It also answered **25 every time**. The [trial](https://pubmed.ncbi.nlm.nih.gov/36331190/) allowed entry from 20. No rearrangement of the hazard ratio recovers the enrolment criterion.

## The same questions under four evidence conditions

Each of the [24 fixed searches](kidney_retrieval.md) generated four separate Gemini 4 Neon calls in prompt-hash order. The model saw the search terms and the same questions about relative hazard reduction and the lowest permitted eGFR. It could abstain on either field and flag conflicts independently. All passages came from the [same guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270580/) except the trial abstract added in the last condition.

| Evidence | Both right | Any wrong number | Abstained on at least one and no wrong number |
|---|---:|---:|---:|
| First paragraph | 1 | 12 | 11 |
| First five | 5 | 4 | 15 |
| Five reversed | 5 | 4 | 15 |
| First five plus trial abstract | 24 | 0 | 0 |

The extra guideline text mainly turned mistakes into unresolved questions. Twenty of the 24 five-paragraph packets contained both accounts. Seeing both made the problem visible. It did not supply an independent reason to believe either entry threshold.

Reversing the five paragraphs changed **zero** answers and zero conflict flags. In both orders Gemini reported the correct effect in all 24 calls. It flagged both eligibility thresholds in all 20 packets with both accounts, gave the correct floor in five, and abstained on the other 15. The remaining four packets gave only the erroneous trial description and all four answers gave 25.

Of the 12 original wrong answers, eight turned into abstentions, two became correct and two stayed wrong with five paragraphs. Two initial abstentions became wrong. In all 11 first paragraphs containing neither account, Gemini abstained on both fields. The trial abstract resolved all 19 outstanding pairs. All 96 responses were parseable.

## What the test measures

This is one deliberately selected conflict, one run per prompt, with an explicit request to check for disagreement. The search grid was fixed before the earlier retrieval experiment. The answer protocol was committed after those rankings were known and before these calls. The model was instructed to use only supplied evidence. Prior knowledge cannot be excluded. Adding the abstract changes the source, its position, the amount of text and its authority label together.

The 24 searches reuse four distinct first paragraphs and 23 ordered five-paragraph sets. Giving each distinct ordered context equal weight changes the fraction with both correct to 25% for one paragraph, 21.7% for five in either order and 100% with the trial. The apparent gain from one to five depends on how searches are weighted. Neither the queries nor the passages are independent clinical observations. These results measure numerical answers on a stress test. They say nothing directly about prescribing or harm.

[Packet generator](kidney_answers.py) · [Scorer](answer_score.py) · [A harder question even the abstract cannot answer](intersection.md)
