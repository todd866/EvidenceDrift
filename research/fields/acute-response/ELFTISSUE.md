# How much platinum response can we predict without looking at the slide?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FELFTISSUE.md). Please use public evidence only.

[ELF, Cancer Cell, Figure 4A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13564370/) reports AUC .761 ± .018 for ovarian platinum response. A three-field lookup table using no pixels averaged **.704** on our own held-out folds. The benchmark contains a substantial signal about where, how and when the tissue was obtained. Whether ELF used that signal remains open.

## One archive, several descriptions of the target

The [TCIA PTRC-HGSOC archive](https://doi.org/10.7937/6RDA-P940) contains 348 images of 174 samples from 158 patients. Every patient ID, collection centre and binary response agrees with the discovery sheet in [Chowdhury et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) after normalising case. The archive and ELF describe progression during therapy or within four weeks as refractory. ELF describes sensitivity by absence of progression throughout therapy. Read literally, those rules overlap for progression shortly after therapy. The original Cell Results also include stable disease in the refractory group and require response without progression within two years for sensitivity. Identical labels cannot tell us which rule classified a particular trajectory. The archive lacks the timelines needed to adjudicate it.

| Tissue represented per patient | Refractory | Sensitive | Refractory fraction |
|---|---:|---:|---:|
| Primary only | 18 | 53 | 25% |
| Both types | 5 | 5 | 50% |
| Metastatic only | 44 | 33 | 57% |

## An image-free benchmark

The [checker](elftissue.py) uses the [archive clinical workbook](https://www.cancerimagingarchive.net/wp-content/uploads/PTRC-HGSOC_List_clincal_data.xlsx). It groups images by patient before splitting. For each training cell it estimates the refractory fraction as (cases + 1)/(patients + 2), giving .5 to unseen cells. It averages held-out AUC across five response-stratified folds, repeated for 500 partitions with seed 37541199. Ranges are the middle 95% of partition means, not population confidence intervals.

| Inputs | Cells | Mean held-out AUC | Partition range | Best pooled ranking using all labels |
|---|---:|---:|---:|---:|
| Tissue | 3 | .649 | .626–.665 | .661 |
| Tissue and centre | 7 | .677 | .632–.707 | .712 |
| Tissue, centre and neoadjuvant flag | 12 | .704 | .666–.737 | .763 |

The last column deliberately uses the answers. For two cells A and B, putting A first earns refractory(A) × sensitive(B) concordances. Reversing them earns refractory(B) × sensitive(A). Sorting by observed refractory fraction maximises each pair together. This is an in-sample ceiling for one pooled score per cell. Its numerical proximity to ELF's fold mean cannot establish equivalent performance.

Training on two centres and testing the third with tissue alone gives AUC .580, .662 and .717 across the held-out centres. Prior treatment is a diagnostic stress test. Thirteen patients have only positive neoadjuvant flags and two have discordant flags across images. We kept discordance as a separate category. These flags cannot be assumed available for a decision before initial therapy.

## What remains within comparable pairs?

The [published protein-only scores](OVSCORES.md) provide a separate check on 135 discovery patients after exclusions. Their pooled AUC is .809 (3,491/4,316 concordant-equivalent pairs). Restricting comparisons to the same tissue and centre gives .786 (495/630). Matching all three fields gives .801 (486/607). Much of the ranking survives this restriction. The matched pairs share patients and the analysis changes which comparisons count.

These protein scores are not ELF outputs. The [ELF repository revision inspected](https://github.com/lilab-stanford/ELF/tree/6f651813558ef6460ca56edb8b05187cfff3f783) did not yield ovarian fold assignments and predictions. The mean difference between our runs and the paper is not a paired estimate of the benefit of pixels. A direct comparison needs identical folds, image scores and an audit of prior treatment at specimen collection. Tissue type itself can reflect real biology. The unresolved question is how well the ranking travels when clinical sampling practice changes.
