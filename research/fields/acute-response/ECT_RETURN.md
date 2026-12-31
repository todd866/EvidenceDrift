# Would people who responded to ECT choose another course?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FECT_RETURN.md). Please use public evidence only.

[Mutz et al. (BMJ, 2019)](https://www.bmj.com/content/364/bmj.l1079) operationalised acceptability as stopping treatment for any reason and explicitly acknowledged that specific adverse effects were outside scope. Their [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC6435996.1/mutj047236.ww1.pdf) includes the Sienaert efficacy report (p. 30, 103) and lists the cognition and satisfaction reports under duplicate data (p. 37, 47–48). Counting a trial once is appropriate. Discarding all companion outcomes when building a clinical evidence database would lose the only direct preference evidence here.

## One trial, three different questions

* [Efficacy](https://pubmed.ncbi.nlm.nih.gov/19081638/) reports 64 of 81 completing the study.
* [Cognition report, §3.3](https://citeseerx.ist.psu.edu/document?doi=a424e90ef72148e5c7e32e1e05474287b13ef22e&repid=rep1&type=pdf#page=3) reports 32 completing a course in each arm, 50 clinical responders and 42 remissions among 64.
* [Satisfaction](https://pubmed.ncbi.nlm.nih.gov/19458534/) reports 48 survey completions (75%) and 58% endorsing another course if their doctor recommended one. Satisfaction was associated with symptom improvement. That association does not identify the response-by-preference table.

If the survey covers the same 64 completers and all 48 answered that item, direct whole-percent rounding gives 28 endorsements and 20 other answers. At most 28 of the 50 responders could have endorsed and at most 16 could be missing. **Between 6 and 20 of the 50 responders therefore gave a non-endorsing answer.** [Lean](EctReturn.lean) checks the lower bound and feasibility of every value in the range given only these margins. A neutral answer is possible. The question concerned a hypothetical recommendation, not actual refusal or harm.

The exact item denominator is unverified. [Python](ect_return.py) enumerates every compatible denominator up to 48. At 45 responses the minimum is four, at 36 it is one, at 33 it is zero. With 48 answers, willingness among all completers could range from 28/64 to 44/64. Five additional endorsements would make a majority. None of these bounds assumes that missing responses resemble observed ones.

## Trial allocation changes within the supplement

Page 20 assigns bifrontal and high-dose right unilateral groups 41 and 40 respectively. Page 81 (spelled Sienart) quotes the opposite allocation and flags attrition. Using 32 completers per arm and bifrontal over unilateral, ordinary odds ratios with log-Wald intervals give

| Source | Discontinuations | OR (95% CI) |
|---|---|---|
| p. 20 |9/41 vs 8/40|1.13 (0.39–3.28)|
| p. 81 |8/40 vs 9/41|0.89 (0.30–2.59)|

Table 6 on p. 94 matches the first calculation. Both are imprecise. The original allocation log and extraction code remain unverified. Neither the correct allocation nor any effect on the network ranking is settled by this check. The response estimate 1.00 (0.31–3.27) is reproduced by 25/32 in each arm. Under the p. 20 allocation, counting every noncompleter as a nonresponder instead gives 0.94 (0.38–2.30), a sensitivity assumption only.

Keep separate records for allocation, course completion, symptom response, questionnaire completion, item response and conditional willingness, linked to a single trial. The key denominator is the number of patients with both endpoints observed. No arm-specific preference comparison follows from the available margins. The script verifies hashes of the review XML and supplement. Trial counts and labels were transcribed manually.

[Do conflicting counts change the pooled discontinuation comparison?](ECT_POOL.md)
