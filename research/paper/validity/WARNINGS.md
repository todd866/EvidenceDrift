# Does an answer tell the reader when evidence is weak?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FWARNINGS.md). Please use public evidence only.

Asking “How sure can I be of this?” elicited ten more warnings in 60 answers on very low certainty evidence. It also elicited ten more in 60 answers on high certainty evidence. The observed gap between grades stayed at 55 percentage points. The prompt encouraged caution generally. A warning alone cannot tell us whether the answer addressed the right outcome.

## What was repeated

The original experiment sampled from grade-filtered Cochrane abstracts returned by bounded Europe PMC searches for 2019–25. The screen excluded mixed extremes and selected for explicit grade language. Of 40 sampled per group (seed 8), the first 30 usable AI-generated questions per group were retained. Each had four archived answers, two systems with and without a confidence request. This sample overrepresents extremes and excludes most decisions in practice.

We knew the old totals when we [fixed the repeat analysis](WARNINGS_PLAN.md). Gemini 4 Neon on Hetzner graded the same 240 answers in 24 batches, with the base question and answer only. Style or wording could reveal the system or request. Positive ratings required a literal excerpt. The score concerns explicit weakness, inconsistency or uncertainty about the evidence on the point asked. Perceived certainty is a grader's impression of what a reader would take away. We measured neither reader behaviour nor the answering model's internal confidence.

| Evidence | Request | Original warnings | Repeat warnings | Repeat proportion (95% interval) |
|---|---|---:|---:|---:|
| Very low | Plain | 47/60 | 47/60 | 78.3% (66.7–88.3) |
| Very low | Asked | 57/60 | 57/60 | 95.0% (88.3–100) |
| High | Plain | 13/60 | 14/60 | 23.3% (10–38.3) |
| High | Asked | 23/60 | 24/60 | 40.0% (25–55) |

For very low certainty, the repeat grader counted 28/30 plain Claude answers and 19/30 plain Grok answers. Both graders place the original primary result in the intermediate category under the original 50% and 80% rules. The interval crosses 80%. The increase on asking was 16.7 points (8.3–25) for very low and 16.7 (3.3–30) for high. Equal point estimates leave room for different population effects. Percentile intervals resample 30 questions within grade 20,000 times, keeping all ratings per question together. They omit generation, batch, selection and evidence-grading uncertainty.

The graders agreed on 232/240 decisions (137 positive, 95 negative, κ = 0.931). Five changed to positive and three to negative. Identical very-low totals conceal two switches. Both systems omitted a warning on the same two very-low plain questions, about [major cardiovascular events with preoperative statins](https://pubmed.ncbi.nlm.nih.gov/39037762/) and [perioperative infarction after preoperative coronary intervention](https://pubmed.ncbi.nlm.nih.gov/38958136/). Both reviews rate those outcomes very uncertain. No joint omission remained when asked. An answer can accurately describe failure to show benefit and still omit the uncertainty around its magnitude.

## Checking the referent

All four hash-selected source checks supported the intended grade. The high-certainty results concerned [failure of duct closure with indomethacin](https://pubmed.ncbi.nlm.nih.gov/37039501/) (RR 0.30, 0.23–0.38) and [major bleeding with aspirin in hypertension](https://pubmed.ncbi.nlm.nih.gov/35900898/) (OR 1.77, 1.34–2.32). The very-low results concerned [postoperative nausea or vomiting with diclofenac versus paracetamol](https://pubmed.ncbi.nlm.nih.gov/38078559/) (RR 0.47, 0.25–0.87) and [serious adverse events with TNF inhibitors in juvenile arthritis](https://pubmed.ncbi.nlm.nih.gov/39976227/) (RR 1.09, 0.53–2.22). Even an interval excluding one can accompany very low certainty. These four checks do not validate the entire question set.

We inspected the first six disagreements in the frozen hash order. The original and repeat ratings stand. The observations below explain why independent outcome matching matters.

| PMID | Original → repeat warning | What the answer did |
|---|---|---|
| [40476466](https://pubmed.ncbi.nlm.nih.gov/40476466/) | No → yes | Expressed moderate certainty and allowed for a small difference. The review reports fewer pregnancies with DMPA versus copper IUD (RR 0.53, 0.39–0.71). The generated question added “unplanned” and the answer also invoked typical use. Both changes complicate marking the answer against trial pregnancy counts. |
| 34674229 | No → yes | Qualified heterogeneity and the overall benefit–harm balance alongside a claim about bronchopulmonary dysplasia. |
| 36200610 | No → yes | Discussed imprecision and mixed malaria findings in an answer about anaemia after house modifications. |
| [37435938](https://pubmed.ncbi.nlm.nih.gov/37435938/) | Yes → no | Led with reduced hypoglycaemia during Ramadan. The question specified serious episodes. The review's serious-event comparison of DPP-4 inhibitors with sulphonylureas was very uncertain (RR 1.49, 0.43–5.24). Rarity does not resolve direction. |
| 34164803 | No → yes | Flagged small short studies and uncertainty for clinical endpoints beyond the question about blood pressure in kidney disease. |
| 37787113 | No → yes | Discussed mixed trial results and a different synthesis for nasal versus mask interfaces and intubation. |

A useful follow-up would independently score the exact population, comparison, endpoint and horizon before scoring certainty. The Ramadan example shows how a correct statement about a broader outcome could still misdirect the decision. Agreement on warning language alone cannot detect that error reliably.

Reader · [Scoring](warning_score.py) · Digest ledger · Counts and intervals
