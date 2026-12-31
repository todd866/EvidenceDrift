# Who gets flagged when everyone is audited?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fopportunity.md). Please use public evidence only.

Gemini returned at least one candidate issue in 94 of 116 papers. Ranking authors or journals by that fraction would give more weight to how much material was available to check than we can currently justify.

## What the model saw

The selected local trauma and fracture collection contains papers with tables. The screening prompt asked about arithmetic, repeated observations, denominators, interpretation and contradictions. Each paper contributed a title, up to 1,800 abstract characters and up to 13,000 table characters. Two table extracts reached the cap. The [replay](opportunities.py) reconstructs those table excerpts from the archived XML. Numeric tokens include labels, confidence limits and dates. They approximate inspection opportunities. An excerpt is not the full paper.

| Numeric tokens in table excerpt | Non-null findings | Papers |
|---|---:|---:|
| 1–145 | 16 | 29 |
| 146–254 | 27 | 29 |
| 255–438 | 23 | 29 |
| 443–1,245 | 28 | 29 |

With each four-paper prompt's flag count held fixed, assigning flags exchangeably within prompts gives an expected 30,375.5 numeric tokens in flagged papers against 32,208 observed. The exact two-sided absolute-deviation tail is 0.0240. Parallel exploratory tests for table count and truncation give 0.156 and 1.00. The smallest tail becomes 0.0721 after a three-test Bonferroni correction. These are post hoc diagnostics. The papers were not randomly assigned to have different lengths, and the model could use the abstract alone. No prevalence or causal effect follows.

## Holding the evidence fixed

The [independent arithmetic screen](deletion.md) retained 11 candidate entries in seven papers across 1,804 entries in 159 columns of 39 papers. Keep that classification fixed. Randomly sample without replacement within each paper, inspecting everything if fewer entries exist than the budget. Given n eligible entries and k retained candidates, a sample of b misses all with probability C(n−k,b)/C(n,b). The [calculator](audit_budget.py) combines paper probabilities under independent draws. It can sample whole columns as well.

| Inspection budget per paper | Expected papers with a retained candidate |
|---|---:|
| 4 entries | 1.19 |
| 10 entries | 2.26 |
| 20 entries | 3.43 |
| 40 entries | 4.94 |
| 80 entries | 6.42 |
| All entries | 7.00 |
| 1 column | 2.30 |
| 2 columns | 3.56 |
| 5 columns | 5.69 |

At four entries there is a 19.24% chance of seeing none. Column and entry budgets have different costs. These calculations presume an inspected candidate is always recognised. They quantify opportunity alone. They do not validate the candidates, model realistic reading order or measure missing errors.

[Lean](Disclosure.lean) makes the incentive problem explicit. Under an exhaustive any-flag rule, adding disclosures can expose an issue and can never clear a previous flag. Under a one-entry random audit, adding clean entries dilutes detection. For m equally likely inspections, p exposing a discrepancy, disclosure benefit b and penalty c, concealing the material pays when p × c exceeds m × b. That toy payoff excludes costs of concealment. Nothing here demonstrates that any investigator made that choice. An institutional audit should report disclosure coverage, unresolved issues, confirmed errors and consequences separately.

## Blinded length experiment

The [generator](calibration.py) takes one eligible denominator per paper with at least nine usable positive entries, then generates synthetic overlapping binary counts. Each of 32 profiles appears once in each condition. Six rows versus the same six plus 30 clean rows, crossed with clean versus one changed percentage in the first six. Changes are 0.3, 1.1, 2.7 or 5.1 percentage points. Tables use one decimal and ties round up. No medical text or article identifiers enter the prompts.

Each of 16 batches has eight different profiles and two examples per condition. The model sees opaque IDs and no answer key. Primary score is exact agreement on the set of wrong rows. Report missed targets and additional flags separately. Count only profiles with all four responses and preserve failures. The paired contrast tests added distractors under this format. It cannot estimate the original broad review's false-positive rate.

### Completed controls

Gemini 4 Neon High returned all 16 batches. [Independent scoring](calibration_final.py) checked the prompt digests, compared the parsed answers against archived outputs and reconstructed the rounding intervals from integer inequalities. The model identified exactly the right set in 32/32 short clean, 32/32 long clean, 32/32 short altered and 32/32 long altered tables. It missed zero of 64 planted errors and flagged zero additional rows among 2,624 correct entries.

There were no discordant short/long pairs in either condition. A paired sign test has zero informative pairs. The same profiles recur across four phases and groups of eight share prompts. Treating all 2,688 entries as independent replications would exaggerate precision. This ceiling result leaves the real-paper gradient unexplained. The synthetic task supplies the correct denominator and the rule. In the [review audit](lr_trace.md#what-can-a-reader-recover-without-the-primary-table), establishing which denominator applies is the task itself.
