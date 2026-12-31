# Did the trial count response and remission separately?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEICESTER.md). Please use public evidence only.

[Brandon et al., pp. 23–24](https://www.psychrights.org/Research/Digest/Electroshock/PBregginCites/EltrcvlsvThrpyLeicestershireTr.pdf#page=3) report that consultants stopped the course before eight sessions for sufficient improvement in 11 of 43 real ECT and 2 of 34 sham completers. The protocol allowed stopping for full recovery. In [Mutz et al., supplementary Table 6a, p. 91](https://pmc-oa-opendata.s3.amazonaws.com/PMC6435996.1/mutj047236.ww1.pdf#page=91), Brandon supplies the only direct binary efficacy evidence for bitemporal versus sham. Both response and remission give OR 5.50 (1.13–26.82). Among positive cells with these completer denominators only 11 and 2 reproduce all three rounded figures by the ordinary log-Wald method. No pair does so with 53 and 42 randomised.

This is evidence of clinical improvement. I found no distinct counts for a symptom reduction threshold and a remission threshold at four weeks. The [review](https://www.bmj.com/content/364/bmj.l1079) allows trial-specific definitions. The reconstruction cannot establish the extraction decision. These are separate analyses, with no double weighting within either. Requiring separately documented threshold counts would leave neither binary endpoint with direct evidence here. The continuous estimate remains −0.77 (−1.24 to −0.31). No network was refitted.

[Lean](Leicester.lean) shows how seven additional late sham recoveries and none on real treatment would reverse the completer rate ordering even if every early recovery persisted. This is a logical example only.

## Which patients discontinued?

Table II withdrawals plus two further sham exclusions leave 47 real and 30 sham, whereas Table III gives 43 and 34. Both total 77. Even before the exclusions, 34 plus ten sham withdrawals exceeds 42. The arm counts require clarification.

| Reading | Real /53 | Sham /42 | Trial OR | With Gregory, direct OR (95% CI) |
|---|---:|---:|---:|---:|
| Withdrawals |6|10|0.41|0.45 (0.19–1.05)|
| Include two further exclusions |6|12|0.32|0.39 (0.17–0.90)|
| Infer from completers |10|8|0.99|0.77 (0.34–1.74)|

[Calculation](leicester.py) holds between-study variance at zero and checks Gregory against three contrasts. Only the middle interval excludes one. These are sensitivities, not corrections. Early successful stopping is separate. The original withdrawal lower limit 0.134989 versus printed 0.14 and Rosa upper limit 19.593 versus 19.60 are negligible discrepancies.
