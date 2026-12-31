# Sixteen first findings checked against their sources

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fspot_review.md). Please use public evidence only.

[Selection and source anchors](spot_review.py) rank the 94 flagged paper IDs by SHA-256 of the preceding private main revision, a colon and the ID. The first 16 were taken without substitution. Each entry considers only the first substantive finding in the response. This was retrospective, with prior familiarity with several articles. One reviewer assessed the material with access to Gemini's explanation. The anchors verify inputs, while interpretation remains a judgement. No unflagged papers were assessed here.

Nine direct numerical discrepancies, five dependent on a definition or model, and two unresolved interpretations. A direct discrepancy can be a harmless reporting error. This is not an estimate of the proportion of invalid studies or of Gemini's sensitivity.

| PMC | Assessment | Source check |
|---|---|---|
| 13327555 | Conditional | Table 1 gives 430 discharge deaths. Table 2 has 124 + 307 = 431 in-hospital deaths. Reconcile coding before equating those outcomes. |
| 3673816 | Direct | Table 1 discharge counts 26 + 72 give 98 versus 99. Admission counts give 143 versus 144. |
| 11684849 | Conditional | Table 3 shows 230 (95.0%). With 418 post-admissions, 55.0% agrees with the reported test against 11/25. Verify the eligible subset. |
| 9887835 | Conditional | Tables 1–2 give 36 patients and adjusted OR 1.79 (1.11–2.89). With a binary indicator and ordinary independent logistic Wald inference, coefficient information is at most 36/4, so SE ≥ 0.333 versus approximately 0.244 implied. Verify coding and variance method. |
| 11133898 | Conditional | Table 3 reports 17.2% complications. No integer numerator over Table 1's 62 controls fits, but 10/58 does. Event totals need not count distinct patients. |
| 11349335 | Direct | Table 2 gives p = .02 for admission. The results text gives p < .0001, consistent with 293/473 versus 287/355. Direction unchanged. |
| 13588819 | Conditional | Table 5 shows Q3 of two days among 19 later arthroplasty patients. Under complete standard quartiles this forces the pooled median among 25 to be at most two, versus three in the abstract. Verify observed times. |
| 13273372 | Unresolved | Table 2 counts of 68 repeat labs, 23 X-rays and 13 CTs permit 68–104 distinct patients. The abstract's 36.4% is possible with nested tests. |
| 4767566 | Direct | Table 1's two mutually exclusive admission headers sum to 220,617 versus 211,504. |
| 11366269 | Direct | Admission GCS mean 13.40 in Table 1 exceeds both subgroup means 13.15 and 12.51 for the stated partition. |
| 9416763 | Unresolved | The abstract describes favourable estimates. Table 4 includes a $976 loss and a $9,967 saving. The discussion acknowledges the downside. Blanket contradiction would overstate the case. |
| 13199829 | Direct | The head/neck row reports 157 (54.0%) among 287. A row denominator of 291 fits that value but 134/291 rounds to 46.0%, versus 46.1% printed. A mixed convention could account for part of the mismatch. |
| 13552341 | Direct | Table 3 gives a 0–9 day range but SD 10.71. Even a two-observation sample has SD at most 9/√2 for that range. |
| 3338082 | Direct | Abstract has 150 of 538 as 26% versus 27.9%. |
| 9601128 | Direct | Results report 45 of 153 as 28.8% versus 29.4%. Several percentages fit a denominator of 156. |
| 9545392 | Direct | [Endpoint trace](lr_trace.md) shows incompatible event totals behind likelihood ratios for the same labelled outcome. |
