# How much evidence did the registry links miss?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FRECOVERY.md). Please use public evidence only.

The initial screen followed RESULT or DERIVED references carrying PubMed identifiers. The [second search](reverse.py) started again from all 1,000 trial identifiers, including the records with no references. We searched PubMed secondary identifiers and title/abstract fields in 40 batches. All 829 unique hits returned a citation. We could map 828 to a sampled trial by a bounded literal identifier in the returned title, abstract or accession fields. No inference was made from the remaining hit. Neither route covers papers that omit an identifier altogether.

## Paired comparison

A strict candidate requires an exact trial identifier in the abstract and the PubMed randomised controlled trial publication type. Both routes use the same criterion. The two routes share metadata and are dependent.

| Result on ClinicalTrials.gov | Both routes | Registry only | PubMed only | Neither |
|---|---:|---:|---:|---:|
| Posted | 102 | 0 | 6 | 156 |
| No posting found | 166 | 0 | 3 | 567 |

Every previously identified strict trial–paper pair reappeared. Starting from PubMed added nine trials, three of which lacked registry results. Among 29,005 treatment trials the estimated gain in candidate coverage was 0.92 percentage points (approximate design-based 95% interval 0.33 to 1.51). The estimated fraction with neither a registry result nor a strict citation was 56.81% (53.79 to 59.82). This measures the limits of two retrieval rules. It is **not a nonpublication estimate**. The known posting rate of 27.0% for the treatment frame falls inside the sample's 23.63–29.01% interval for that same quantity.

[Calculation](detection.py) · Counts. We treated the hash sample as simple random sampling without replacement within year, weighted by annual trial counts, and used a normal interval with finite-population correction. The gain is sparse. The raw nine trials are more informative than extra decimal places. Sampling errors do not cover indexing or classification errors.

## What the nine extra records contained

This is a post hoc abstract check against the first currently listed primary outcome. We looked for a quantitative comparison of that outcome in the main trial report. We did not verify the original prespecified analysis or every assessment time. The source trace distinguishes missing links from background links. Five trials had a numerical comparison of the main outcome, including positive and null results. Four require different handling.

| Trial and article | Assessment |
|---|---|
| [IMpower131](https://clinicaltrials.gov/study/NCT02367794) · [report](https://pubmed.ncbi.nlm.nih.gov/32302702/) | Progression-free survival comparison in the intention-to-treat population. Overall survival was also reported separately. |
| [fRida](https://clinicaltrials.gov/study/NCT02370238) · [report](https://pubmed.ncbi.nlm.nih.gov/34476645/) | Numerical progression-free survival comparison. Two different identifiers in one abstract, examined below. |
| [Tilavonemab](https://clinicaltrials.gov/study/NCT02880956) · [report](https://pubmed.ncbi.nlm.nih.gov/36730056/) | Change in CDR-SB at 96 weeks reported against placebo. |
| [CANDOR](https://clinicaltrials.gov/study/NCT03158688) · [report](https://pubmed.ncbi.nlm.nih.gov/32682484/) | Progression-free survival comparison. The reference is labelled BACKGROUND along with a later analysis and a quality-of-life report. Count the trial once. |
| [Copper IUD](https://clinicaltrials.gov/study/NCT03505047) · [report](https://pubmed.ncbi.nlm.nih.gov/33579718/) | Six-week use compared across randomised arms. Distinguish the original device from any replacement. |
| [Employment](https://clinicaltrials.gov/study/NCT02400736) · [report](https://pubmed.ncbi.nlm.nih.gov/32066380/) | Baseline and methods paper. Defining steady employment does not report the treatment contrast. |
| [EB-StaR](https://clinicaltrials.gov/study/NCT02993211) · [report](https://pubmed.ncbi.nlm.nih.gov/41177716/) | Post hoc analysis involving adjuvant therapy. Matching the one-year outcome alone would admit a different question. |
| [Daprodustat](https://clinicaltrials.gov/study/NCT04640311) · [report](https://pubmed.ncbi.nlm.nih.gov/37125459/) | Part A is described, but a Part B bioequivalence result cannot stand for the requested Part A exposure contrast. |
| [Wound healing](https://clinicaltrials.gov/study/NCT07439068) · [report](https://pubmed.ncbi.nlm.nih.gov/43052952/) | Registry time frame says baseline. The abstract discusses postoperative healing and explicitly notes retrospective registration. Timing unresolved. |

## How a precise identifier leads to the wrong experiment

The [fRida article](https://pmc.ncbi.nlm.nih.gov/articles/PMC8558154/) identifies NCT02370238 in its abstract body. Its registration line gives NCT01861054, also the only accession returned by PubMed for that citation. The two identifiers refer to different populations. The metastatic combination trial's [participant flow](https://clinicaltrials.gov/study/NCT02370238?tab=results) confirms the paper's 62 and 61 randomised participants. The [other study](https://clinicaltrials.gov/study/NCT01861054) was a 20-participant early breast cancer pilot. The stated date matches first posting for the metastatic trial. The metastatic registry's overall enrolment field of 194 is a separate measure and was not used as the randomised denominator.

An agent that trusts the accession alone would attach a real comparison to the wrong study. Checking disease stage, comparison and arm counts resolves the identity here. The mismatch does not disprove the treatment result or establish intent. [Recheck](recovery_check.py).
