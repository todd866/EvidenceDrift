# Did antidepressant decision support prevent stopping or switching?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPETRUSHKA.md). Please use public evidence only.

[PETRUSHKA](https://doi.org/10.1001/jama.2026.1327) randomised access to a consultation combining drug predictions, a shortlist and patient preferences. At eight weeks, **43% of the observed difference in stopping the original drug came from fewer switches**. The remaining difference favoured support too. Changing to a better drug and abandoning medication count alike in the primary endpoint. Dose changes on the same drug do not count.

## Reconstructing the endpoint

[Methods, Figure 2, Tables 1–2 and the paragraph immediately after Table 2](https://jamanetwork.com/journals/jama/fullarticle/2845910) supply the denominators and switch counts. Differences are percentage points, support minus usual care. Approximate 95% Wald intervals below use independent raw proportions. The component analysis is exploratory.

| Week eight | Support | Usual | Raw difference (95% interval) | Range completing all eligible records |
|---|---:|---:|---:|---:|
| Off original drug | 41/241 | 69/252 | −10.37 (−17.64, −3.10) | −15.26 to −4.89 |
| Switched drug | 15/241 | 27/252 | −4.49 (−9.38, +0.40) | −9.80 to +0.56 |
| Off original drug without switching | 26/241 | 42/252 | −5.88 (−11.92, +0.16) | −11.07 to −0.71 |

The last row assumes the two categories in Methods exhaust discontinuation. It says nothing about psychotherapy or other care. The ratio 4.49/10.37 describes the observed difference. It cannot tell which switches were appropriate. The reported adjusted primary relative risk was 0.62 (95% CI 0.44–0.88), similar with multiple imputation (0.63, 0.45–0.89).

Each range assigns the 12 and 15 missing eligible outcomes every possible binary completion, separately for each row. The extremes across rows need not be jointly attainable. This addresses unknown records in this sample. Sampling uncertainty is separate, hence the residual can keep its sign across completions while its confidence interval crosses zero.

* **Size.** Of the 13 × 16 possible pairs of missing event counts, only zero additional stops with support and all 15 with usual care reach the design benchmark of 15 points in the raw eligible sample. These pairs are not equally probable. The adjusted primary interval includes that size. The design benchmark is neither a test of superiority nor a universal minimum benefit.
* **Exclusions.** Of 540 randomised, 18 versus 2 were excluded as ineligible. Hypothetically defining outcomes for everyone gives −16.84 to +0.55 points. Reversal requires exactly 29 versus 0, 30 versus 0 or 30 versus 1 additional events out of 30 and 17 unknown. This extreme stress test requires a meaningful initial prescription in excluded patients.
* **Duration.** At 24 weeks 77/224 versus 97/240 discontinued. Completing to 253 and 267 gives −16.01 to +5.57 points. The reported adjusted RR was 0.85 (0.67–1.07). Persistence of the early advantage is uncertain.

## How did patients fare?

At eight weeks the self-rated depression difference was −0.47 PHQ-9 points (95% CI −1.52 to +0.59). At 24 weeks it was −1.92 (−3.06 to −0.78), with 258/520 observed. Observer-rated HAM-D at 24 weeks was −0.25 (−1.51 to +1.02), with 270/520 observed. Different instruments, respondents and precision preclude inferring a disagreement just from significance. The [institutional manuscript, results](https://research-information.bris.ac.uk/ws/files/483783006/Cipriani_et_al_PETRUSHKA_Trial_REVISION_Manuscript_to_coauthors.pdf#page=13) reports no clear difference in functional impairment or capability wellbeing. This does not establish equal functioning.

Two reporting details matter for automated extraction.

1. The manuscript gives adjusted EuroQol visual analogue scale differences of −1.65 (−5.36 to +2.05) and +4.28 (+0.20 to +8.37) at eight and 24 weeks. JAMA Table 2 reverses both contrasts exactly. Reversing direction is legitimate. But the eight-week **prose** combines −1.65 with the reversed interval (−2.05 to +5.36), centred at +1.655. At 24 weeks the means of 70.3 versus 66.8 and both narratives favour support. A parser using just the signed coefficient could reverse that interpretation. The [released Stata code](https://github.com/PC-CTU1/PETRUSHKA/blob/2b7c6c53693d9df4554d83de4e2fcc7a167a7d1d/Program%203%20-%20Analysis%20v6.do#L10686-L10704) labels its contrast support versus usual care. We did not rerun it on participant data.
2. The discussion calls the planned drop from 35% to 20% an RR of 0.42. The ratio is 20/35 = 0.571 and the relative reduction is 0.429. A subsequent reference to 15% as the expected support rate also differs from the stated 20% target. These labels leave the observed counts intact.

## What would a hospital be buying?

Even with complete follow-up the trial cannot isolate drug ranking. Suppose 270 per thousand stop under usual care and 170 under the package. A preference discussion alone might yield 220 or 120. Both improve on usual care. Adding ranking then prevents 50 stops or causes 50 per thousand, with identical measured arms. These are illustrative risks.

Randomising disclosure of the ranking while keeping preferences, consultation time, drug menu and follow-up fixed would test the additional value. Record the initial choice, reasons for switching and function after switching. [Our comparison of citing papers](../AI_CITATIONS.md) tracks which claims travel beyond these experiments.

[Lean 4.36.0](Petrushka.lean) checks the sign, target and reversal conditions and the component counterexample. [Python](petrushka.py) enumerates completions, calculates intervals and checks contrast reversal. Run `lean Petrushka.lean` and `python3 petrushka.py` here.
