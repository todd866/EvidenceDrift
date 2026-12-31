# Who can challenge the comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FARMCHECK.md). Please use public evidence only.

[Screen](armcheck.py) of 601 posted trial records. Require at least three groups, least-squares means in one category, numeric values for every group and pairwise contrasts labelled LS mean difference or mean difference (final values or net). Allow either orientation and half the printed last unit on each of three values. A mismatch can arise from different estimands. A match only establishes arithmetic compatibility.

35 trials yielded 183 contrasts. The tagged pair alone fit 153. Another 26 fit the tag and alternatives. Two fit only another pair. Two fit no pair. All 95 explicitly labelled LS contrasts fit their tags. The four exceptions come from two records, each independently re-fetched. One motivated this screen. No prevalence estimate follows.

* [331-12-282](https://clinicaltrials.gov/study/NCT01727726?tab=results). The [MADRS comparator conflict](MADRSPAIR.md) recurs for disability. The registry tags brexpiprazole and quetiapine for −0.23, p=.1334. Their displayed changes differ by −0.65. Brexpiprazole versus placebo gives −0.23. The disability discrepancy is an arithmetic flag. The [paper](https://doi.org/10.1080/03007995.2018.1430220) confirms the comparator for MADRS.
* [331-10-227](https://clinicaltrials.gov/study/NCT01360632?tab=results). The amended population has placebo +6.33. The [FDA review](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2015/205422Orig1Orig2s000MedR.pdf#page=53) and [journal report](https://www.psychiatrist.com/jcp/adjunctive-brexpiprazole-mg-patients-major-depressive/) both give −6.33. Correcting the sign reconciles both comparisons within rounding. Subtracting the printed means for 3 mg gives −14.62 instead of approximately −1.96. The registry contrast itself is −1.95. This error affects an extraction that recomputes the contrast from arms. It does not establish an error in the published estimate.

## Which patients count?

The [FDA summary review](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2015/205422Orig1Orig2s000SumR.pdf#page=8) distinguishes inadequate response at the end of eight weeks from persistent inadequate response throughout. The amended eligibility criteria were introduced under blinding. The primary analysis plan stayed unchanged. The paper reports the restricted population in the foreground and directs readers to the supplement for the full population. An analysis can be planned as supportive without being the designated primary test.

| Study 227 | N | 3 mg vs placebo | 1 mg p | 3 mg p | Reject either dose under Hochberg |
|---|---:|---:|---:|---:|---|
| Original efficacy set | 669 | −1.52 | .0925 | .0327 | No |
| Amended criteria | 627 | −1.95 | .0737 | .0079 | Yes |

The earlier [paired analysis](MADRSPAIR.md) deliberately used nominal .05. For this particular trial the two-dose rule changes its interpretation. The [clinical reviewer](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2015/205422Orig1Orig2s000MedR.pdf#page=102) describes a request after unblinding to rely on alternative analyses. The summary reviewer accepted the clinical reasoning and treated 227 as support for the positive study 228. [Lean](Real.lean) checks the rounding impossibility and decision arithmetic. It cannot decide which population best represents a patient.

## Test the institutional safeguard

In a simulated evidence review randomise teams to registry arms alone, a reconciled evidence packet, or the packet plus independent challenge and authority to defer. Vary which decision is the default and the administrative cost of disagreement independently. Include clean controls and credible but wrong overrides. Use blinded scoring of comparator identification, preservation of both populations, correct uncertainty, unjustified denials and successful corrections before execution. Measure who noticed an issue and who could act on it separately. The records above do not measure actual clinician performance or payer behaviour.
