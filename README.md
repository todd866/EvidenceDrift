# LeanScience

## How bad science becomes medical evidence

A medical review counted **38 serious adverse events as 38 people**. The trial reported that **12 people** in the placebo group had those events. Four of them accounted for 27.

The review rated the evidence for that comparison **high certainty**. When we corrected that one row, the pooled safety result lost statistical significance.

| Risk of a serious adverse event | As published | Counting affected people |
|---|---:|---:|
| Risk ratio in the trial | 0.48 | 1.19 |
| Risk ratio across 11 trials | 0.83 | 0.91 |
| Pooled 95% confidence interval | 0.71–0.97 | 0.80–1.03 |

The trial estimate reversed direction. The pooled estimate still favoured treatment, but the data were also consistent with equal risk. [Read the trial table and the recalculation.](evaluation/safety.md)

**How many times can a claim pass peer review before somebody checks what was counted?**

LeanScience traces published claims back to the data, recalculates the results and follows errors into reviews, guidelines and AI answers. We translate claims into [Lean](evaluation/lean_science.md) so a computer can check exactly what follows from the numbers. Sometimes the arithmetic is impeccable and the study still cannot answer the question being asked.

## A safety audit without blame

A mistake in a table can become a sentence in a review, a rule in a hospital and an answer a medical student learns by heart. The people at every step might have done exactly what their profession expected. Which checks failed, and would correcting the mistake change care?

We publish working findings so anyone can challenge them. We show what the source says, what we inferred, what still holds and where a different interpretation would matter. The same scrutiny applies to our own work. [Report a correction](https://github.com/todd866/LeanScience/issues/new) with the public source and the step you dispute. We keep corrections visible.

## How solid is the evidence behind clinical practice?

[Explore the open research notebook](research/README.md). Would the conclusion survive missing trials, a different outcome or a change of hospital? Where does clinical experience supply something the study never measured? [Browse the analyses](research/CATALOG.md) or [look up a source](research/index.json). Working notes are public so readers can challenge them before independent review.

## Follow a claim

| What went wrong | What the audit found |
|---|---|
| [Every lab profile appears in both arms](findings/ST-195.md) | In a surgical trial, 99 populated rows contain 31 different lab profiles. All 31 cross treatment arms. The primary handling result survives. |
| [Did the same patients stay better?](evaluation/responder_windows.md) | Pain response went from 30.9% to 30.4%. Anywhere from 1 to 111 people could have changed status. [Across 46 trials](evaluation/within_trial.md), one coding decision moves the audit itself across p=.05. |
| [Thirty signs can change in one stroke trial](evaluation/stroke_profiles.md) | Keep all four-way event counts. Two compatible tables give opposite answers for 30 of 32 profiles. A simple prediction rule still got 31 right. |
| [Two subgroup results, opposite answers at their intersection](evaluation/intersection.md) | Two tables reproduce every count used in the calculation. The difference reverses for people with both characteristics. |
| [What did “similar” buy?](evaluation/appraisal.md) | In an NHS appraisal, 13 comparisons include equality. Only two intervals fit inside 0.80–1.25. Two tables repeat a separate error that moves a subgroup interval below one. |
| [Adding the trial name made the search worse](evaluation/kidney_retrieval.md) | One guideline gives 18% and 28% for the same trial. Requiring a citation in the same paragraph drops the correct answer. |
| [The same 10,584 people, two kidney results](evaluation/scored.md) | The event count rose from 89 to 223 when the investigators changed records. Lean bounds how many patients changed classification. |
| [The missing decimal in a kidney guideline](evaluation/guideline_changes.md) | The placebo discontinuation rate changed from 0.6% to 6% between editions. Both cite the same table. |
| [A treatment comparison loses its control group](evaluation/response_plot.md) | In a retracted cancer review, the lowest point on a plot labelled OR has the largest odds ratio. All four points track one arm alone. |
| [Which trials get heard?](evaluation/trial_reach.md) | Trials below p = .05 made up 36% of a registry sample and 72% of trial–citation pairs. The pattern differed by lead sponsor. |
| [Which trial results can a machine find?](evaluation/channels.md) | Following publication links raised the share of trials with p below .05 from 36% to 46% in a registry subset. [A COVID-19 trial](evaluation/panamo.md) shows which analysis regulators used. |
| [When a retraction notice gets flagged](evaluation/notice_roles.md) | 13,216 notices appeared on two warning lists. Their only flagged references were the papers they retracted. |
| [22,581 meta-analysis records](evaluation/signal_map.md) | Our interval checks missed every retracted paper in the set. [Four cardiology trials](evaluation/endpoint_history.md) give p = .060 or .048 depending on the estimator. |
| [The p-values fit the opposite rows](evaluation/interval_audit.md) | A diabetes review claimed a significant association in its Asian subgroup. Its own counts give p = 0.340. A later paper repeated the claim. |
| [How 20 rats became 25](evaluation/wound_allocation.md) | Five groups of five came from a set of 20. A systematic review kept the group sizes and lost the contradiction. |
| [A diagnosis came from the wrong question](findings/ST-157.md) | A study of zinc and lung disease used a thyroid question to identify COPD. Its analysis turned 4,274 people into 67,502 observations. |
| [Does metformin work better in Taiwan?](evaluation/metformin.md) | A cancer review changed what it measured when it crossed a border. It also counted the same 3,963 people twice. |
| [Nine trials passed a ten-trial minimum](evaluation/ten_trials.md) | The screening code counted rows. Several doses shared the same placebo patients. |
| [An abstract overstated a result](evaluation/citation_claims.md) | The combination treatment supposedly beat metformin alone on bone metastasis. Both groups had zero observed cases. Two later papers carried the comparison forward. |
| [How hindsight inflated a warning system](evaluation/warnings.md) | A later archive made 37 retractions look predictable. The original files showed zero. For 35 of those papers the warning and retraction entered the archive together. |
| [The same statistics support opposite conclusions](evaluation/interaction.md) | Two synthetic populations agree on every pairwise table and both summary odds ratios. The drug interaction reverses. A [Lean proof](lean/Interaction.lean) shows why no algorithm can recover its direction from those inputs alone. |

The [citation compiler](evaluation/lean_science.md) indexed 61,690 links. We matched 123 to full-text references and checked selected claims in Lean.

## What happens when AI reads this literature?

A model can cite the right paper, repeat its abstract faithfully and still give the wrong answer. In our [citation audit](evaluation/citation_claims.md), Gemini accepted a review’s claim against the source abstract. With the animal results available, a second assessment caught the zero-versus-zero comparison.

We want to know which mistakes AI repeats, which it can catch at scale, and when the only honest answer is that the published evidence has thrown away information the decision requires.

## Check our work

[Casebook](CASEBOOK.md) · [All findings and corrections](findings/README.md) · [Investigations](evaluation/README.md) · [Calculations](findings/checks/) · [Formal proofs](lean/)

The casebook is a selected collection. It cannot tell us what fraction of medical science is wrong. Two AI checks can share a blind spot. On rechecking 156 findings about printed numbers, we found eight where the paper was right and two where the problem lay in the archive copy. We corrected the wording on 88 of our own pages. [See the record.](findings/README.md)

A proof checks the stated assumptions. A person still has to ask whether those assumptions describe the patient, the measurement and the decision. The pages identify what was checked and what remains open. The project’s AI audits have not had independent human verification.

[Challenge a finding](https://github.com/todd866/LeanScience/issues/new) with the record ID and a public source, or [contribute a check](CONTRIBUTING.md). Keep patient data out of issues.

LeanScience is becoming part of a larger project. [Dimensional Unification](https://github.com/todd866/dimensional-unification) explains the idea behind it in plain words and lists the related repositories.

[JSON](findings/index.json) · [CSV](findings/observatory.csv) · [Web Annotations](findings/annotations.jsonld) · [Local file checks](METHODS.md) · [MITNC licence](LICENSE)
