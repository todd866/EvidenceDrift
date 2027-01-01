# How far beyond the divers did the Jeju allele spread?

> **Working analysis · open for review.** AI-assisted comparison of aggregate reference frequencies and conditional sample compositions. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jeju%20pooled%20frequency). The most useful check would be the allele counts and called chromosome totals by occupation for the exact sample behind the reported frequency.
[A comparison of two nearby markers](JEJUTAGS.md) checks whether similar allele frequencies also imply similar local genetic backgrounds.


A community can depend on divers even when few people dive. If families marry across occupations, descendants who never enter the water can inherit variants that helped earlier divers. But recruiting roughly as many divers as other residents can also make an allele concentrated among divers look common across an island.

[Aguilar-Gómez and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12129667/) report the C allele at rs66930627 at 33% in Jeju and 7% in mainland Korea. They found an association with maximum diastolic pressure in a simulated dive, including in an analysis restricted to Jeju. They also report very low genome-wide differentiation between divers and island controls (FST 0.00031). A genome-wide average cannot tell us the frequency difference at one selected marker.

**If the reported 33% came from the 51-person pool reconstructed below, keeping the frequency among non-divers at or below 10% would require a minimum gap of about 45.77 percentage points between occupations.** This makes an extreme concentration among divers a demanding explanation. The pooled number by itself still permits it.

## A regional contrast

I checked [Ensembl's aggregate counts](https://rest.ensembl.org/variation/homo_sapiens/rs66930627?pops=1;content-type=application/json) at chromosome 1 position 161704797 on GRCh38 against the marker in [supplemental Table 2](https://aguilar-gomez.github.io/files/publications/2025AguilarGomezHaenyeo.pdf). The [1000 Genomes Phase 3](https://www.internationalgenome.org/faq/what-are-the-different-data-collections-available-for-1000-genomes/) East Asian panel contains 74 C copies among 1,008 chromosomes, or 7.34%.

| Reference sample | C copies / chromosomes | Frequency |
|---|---:|---:|
| Beijing Han (CHB) | 14 / 206 | 6.80% |
| Chinese Dai (CDX) | 13 / 186 | 6.99% |
| Southern Han (CHS) | 15 / 210 | 7.14% |
| Kinh (KHV) | 15 / 198 | 7.58% |
| Tokyo Japanese (JPT) | 17 / 208 | 8.17% |

The South Asian and European panels have 336/978 (34.36%) and 389/1,006 (38.67%) respectively. So the Jeju figure stands out regionally while similar frequencies occur elsewhere. These panels lack comparable occupational histories. The same allele can occur on different genetic backgrounds and for different historical reasons. Its frequency cannot diagnose a diving history. The reference samples include both sexes and overlap populations used by the original authors, who selected female comparison participants. This is a scale check, not an independent replication of selection or physiology.

## What was pooled?

The paper reports 27 divers and 30 other Jeju women sequenced, two Jeju exclusions for relatedness, five reassigned to a mainland category and one external participant assigned to the Jeju control category. The authors' [frequency script for demographic analyses](https://github.com/aguilar-gomez/haenyeo/blob/186ed215a05a8806988a0fcd7c421d3cee78def6/9.DemographicInference/generateFrq.sh) combines the two Jeju labels before tabulating frequencies. I could not establish that this particular script produced the 33% in the text.

Suppose all changes applied in sequence, all retained participants had two called copies, and the reported percentage was rounded to the nearest whole percent. Then 57 − 2 − 5 + 1 = 51 participants give 34 C copies among 102. I allow 20–27 divers because the seven departures could fall in either group. This deliberately ignores any additional constraints on the allocation. If the original 57 instead supplied the number, 38 of 114 copies would fit. Dosage-based estimates, missing calls or ancestry-component estimates could invalidate both reconstructions.

I enumerated every integer split of the 34 copies. The smallest gap compatible with at most 10% among non-divers occurs with 29/52 among divers and 5/50 among others. This is a mathematical example, not a reconstruction of individual genotypes. Conversely, 18/54 and 16/48 give exactly equal frequencies. The 10% ceiling is a round sensitivity choice above all five regional estimates.

## What if only one in ten dives?

Hold the two sample frequencies fixed and give divers a hypothetical weight of 10% instead of their share of the recruitment sample. The table shows how the answer depends on the maximum allowed difference in either direction. No row estimates the actual workforce or the island frequency.

| Assumed maximum gap | Possible non-diver frequency | Frequency after reweighting |
|---|---:|---:|
| 5 percentage points | 31.25–35.42% | 31.64–35.02% |
| 10 points | 28.85–38.00% | 29.76–37.08% |
| 20 points | 22.92–43.75% | 24.88–41.78% |
| Unrestricted | 0–70.83% | 6.30–63.75% |

These ranges concern sample allocations. They omit sampling error, family clustering and differences between recruited women and everyone else. In particular, even knowing that non-divers carry the allele would leave its route into those families unresolved.

For a much older coast, I would keep marriage across specialised households, recruitment through [mothers and mothers-in-law](DIVERLINKS.md), standing genetic variation and [changes in access to work](DIVERKIN.md) in the same history. A measured occupational split would narrow the present-day possibilities. To infer movement out of a specialist group would still require evidence about earlier frequencies and recruitment. The marker gives no direct information about brow shape, skeletal weight or seafaring.

## Replay

Run `sh replay_jejupool.sh` here with Python 3.10+, curl and Lean 4.36.0. [Replay](replay_jejupool.sh) checks hashes for the article and frequency script, reads the latter as text and checks a canonical digest of the Phase 3 allele counts in [Python](jejupool.py). The five regional sums reconcile to 1,170 C copies among 5,008 chromosomes. [Full output](jejupool.txt) · [independent allocation checks](test_jejupool.py) · [Lean](JejuPool.lean). Lean verifies the rounding and the weaker strict bound of 45 points under the stated assumptions. Enumeration supplies the sharp bound.
