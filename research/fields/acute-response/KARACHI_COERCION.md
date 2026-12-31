# Did voluntary admission mean the patient felt free to choose?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FKARACHI_COERCION.md). Please use public evidence only.

[Karachi inpatient study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6734997/) classified 47/53 voluntary and 7/34 involuntary admissions as high perceived coercion. The difference is 68.1 percentage points in the unexpected direction. The seven breakdowns in Table 2 each sum to 54/87 (62.1%) high, while the Results say 70%. They are seven views of one sample.

The study used interviews within 24 hours at one private hospital, excluded acute psychotic symptoms and had 14 refusals. The authors describe family-led admission and distinguish local practice from formal legal process. The Ministry's legal classifications, the hospital label, the patient's sense of agency and their opinion about needing care are different questions. Check coding direction, translated items and admission classification against original records before interpreting the reversal.

## Could a different threshold erase it?

[European EUNOMIA analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3227658/) uses at least three points on the five-item scale. Karachi uses two. EUNOMIA recruited voluntary patients on the basis of high perceived coercion, so its included voluntary group cannot estimate prevalence among all voluntary admissions.

[Python](karachi_coercion.py) parses the pinned Karachi table. Assume complete binary items, ordinary integer sums and nearest rounding of the reported mean 3.06 and SD 2.09. Enumerating all score histograms consistent with 33 low and 54 high gives 31 possibilities under sample SD and 30 under population SD. In both, zero to eight participants scored exactly two. [Lean](KarachiCoercion.lean) checks the upper bound from the integer moments. Even placing all eight in the voluntary group leaves 39/53 versus 7/34, a difference above 52 percentage points. This sensitivity result depends on the table and moments being accurate. It establishes neither valid translation nor comparability across settings.

## A second scale fails an arithmetic check

The three-item Voice/Process Exclusion Scale has reported mean 1.75, SD 0.53 and high defined as above the mean. For 87 complete integer scores, the total must be 152 and the sum of squares 290 under either SD convention. If the counts at 0,1,2,3 are a,b,c,d, then a+d=4 and c+d=65+a−d. Thus 61–69 people must score at least two.

The paper gives 44% of 34 and 41% of 53 high. Even allowing a full percentage point of rounding gives 15 and 22, totalling 37. For 37 high at that mean, the minimum population SD is 0.912 (50 ones, nine twos, 28 threes). Also 22/53 rounds to 42%, so 41% already needs extra tolerance. The reconstructed high/low comparison gives Pearson p=.810 and two-sided Fisher p=.828. The paper describes both subscale differences as significant. Its negative-pressure percentages yield Pearson p=.040 and Fisher p=.053. These tests address the displayed proportions only. The original test and any item-level missingness need verification.

This is a conditional incompatibility. A different scoring rule, denominator or transcription could change the diagnosis. No evidence of intent. Keep the arithmetic failure separate from the substantive question of whether a patient could refuse admission.

[Which experiences must overlap, and what did later studies cite?](COERCION_OVERLAP.md)
