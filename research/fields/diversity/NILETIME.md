# How much continuity can we trace along the Nile?

> **Working source audit · open for review.** AI-assisted comparison of published ancestry models. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Nile%20continuity). The complete set of rejected fits and source choices would help assess how much the results depend on the comparison panel.

[Follow the comparison into East African pastoralist populations](NILEHERD.md).

**The broad North African connection is more stable than the choice of a particular local ancestor.** Of 78 present-day samples with a reported fit, 37 always use the Old Kingdom Egyptian reference, 10 always use the Middle Neolithic Moroccan reference and 31 admit either. The study also finds evidence of change between two ancient Egyptian sites. Neither result identifies where people crossed out of Africa tens of thousands of years earlier.

[Whole-genome ancestry of an Old Kingdom Egyptian](https://www.nature.com/articles/s41586-025-09195-5) cites [Pagani et al.](https://doi.org/10.1016/j.ajhg.2015.04.019) as the source for its modern Egyptian comparison (Methods, reference 164). That links the sampling base to the [northern exit argument](NILEMASK.md). The two analyses measure different things. Here qpAdm tests whether weighted reference populations account for a target's genetic relationships to other groups. A fitting reference can stand in for an unsampled relative. Its label does not identify a literal migration from the excavated site.

## Between two ancient sites

The study compares one person from Nuwayrat (2855–2570 BCE) with two from Abusir el-Meleq (787–544 BCE). The authors reject a model with Nuwayrat alone as the source for the later pair (p = 0.0000003). Both reported two-source fits in [Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12367555.1/41586_2025_9195_MOESM4_ESM.xlsx) include a Bronze Age Levant reference. Its estimated share is 55.5% alongside Nuwayrat and 64.5% alongside Middle Neolithic Morocco. The authors explicitly discuss both fits.

How different are the histories behind those labels? Table S6 represents Nuwayrat as 77.6% related to Middle Neolithic Morocco and 22.4% related to Neolithic Mesopotamia in its main two-source fit. Substitute those proportions into the 44.5% Nuwayrat share of the later model.

| Representation of the later pair | Morocco | Mesopotamia | Levant |
|---|---:|---:|---:|
| Substitution through Nuwayrat | 34.5% | 10.0% | 55.5% |
| Direct three-source fit in S7 | 35.8% | 18.2% | 46.0% |
| Standard errors of direct fit, in points | 5.8 | 26.0 | 28.0 |

The combined eastern share changes little. Splitting it between the two eastern references is much less precise. If the three coefficients sum to one in each resample, the implied correlation of the Mesopotamia and Levant estimates is **−0.98**. The variance of their sum must equal the variance of the Moroccan coefficient. Subtract their individual variances and divide by twice the product of their standard errors to obtain the correlation.

Substitution illustrates the arithmetic of the labels. The studies of the earlier and later samples use different marker sets and rotating references. This calculation cannot replace a joint fit. Three people from two sites cannot separate change through time from differences between communities.

## How much does model choice change the modern comparison?

Table S8 has 241 accepted rows for 78 targets, including 63 with multiple fits. Another 22 targets have no reported fit. Each accepted row contains exactly one of Nuwayrat and Morocco. For 30 of the 31 targets admitting both alternatives, we can exchange these references while holding the other two source labels fixed. The median absolute change in the swapped coefficient is 5.1 percentage points. For each target we use the matched pair with the highest smaller p value.

![Counts of fitted samples and mean shares for each reference under alternative model choices](niletime.png)

For each source separately we select its smallest and largest share per target, counting an absent source as zero, then average the 78 values equally. The orange marker uses each target's highest-p fit. These ranges reflect **choice among reported models**. They exclude coefficient uncertainty, rejected models and the 22 unfit targets. A larger p value does not give a model a higher probability of being historically correct.

| Reference | Minimum mean | Highest-p mean | Maximum mean |
|---|---:|---:|---:|
| Nuwayrat | 25.2% | 35.1% | 51.3% |
| Nuwayrat or Morocco combined | 49.2% | 53.2% | 60.3% |
| Levant or Caucasus combined | 26.5% | 33.1% | 37.3% |
| Mota or Congo combined | 11.2% | 11.9% | 12.4% |

We recompute each combined range within rows. Individual extrema need not be jointly attainable. The groupings describe substitution among these proxies and carry no claim that their histories were interchangeable. The authors note that including Bronze Age Anatolia reduced the number of fits and removed it from this analysis. Even within S8, raising the p cutoff from .05 to .10 leaves only 50 targets. The fitted sample changes with the selection rule.

## Two published ranges need clarification

The article's modern ancestry paragraph gives upper endpoints of 56.0% for Mota and 52.0% for Congo. Neither is reached by any corresponding point estimate in S8.

| Maximum among rows including that reference | Mota | Congo |
|---|---:|---:|
| Highest-p rows | 16.6% | 26.5% |
| All reported fits | 26.8% | 26.5% |
| Figure 4b bar heights | 16.6% | 26.5% |

The Nuwayrat, Morocco and Levant ranges in the prose agree with highest-p rows at the printed precision. We recover 75 three-colour stacks in Figure 4b. Matching by source and normalised segment height, 74 agree with distinct highest-p rows within 0.01 percentage points per segment. The remaining discrepancy is about one point under the assignment. The reason for the different counts is unresolved. The figure and workbook support the presence of both components while leaving the two stated maxima unexplained.

## Implication for the exit question

Recent changes in the Nile valley can coexist with deeper continuity. This record supplies a reason to test whether [similarity to present-day panels](NILESPLIT.md) tracks old geography after later exchange. It cannot date that exchange to the initial expansion, establish a Gulf hub or choose between Sinai and the southern Red Sea. A particularly informative comparison would put ancient genomes from several Nile and Red Sea sites of similar ages against the same sources, including failed fits.

## Reproduce

Run `sh replay_niletime.sh` here with curl, uv and elan. The [replay](replay_niletime.sh) downloads the public PDF and workbook, verifies hashes in the [code](niletime.py), checks the [aggregate output](niletime.txt) and chart and runs [tests](test_niletime.py). It reads published summaries and vector shapes. No genotypes or target identifiers are distributed. [Lean](NileTime.lean) checks the count decomposition and substitution arithmetic. This is a reanalysis of reported fits, without refitting qpAdm.
