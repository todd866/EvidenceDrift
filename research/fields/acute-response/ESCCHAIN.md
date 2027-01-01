# Two odds ratios reappear as risk ratios across three antidepressant reviews

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FESCCHAIN.md). Please use public evidence only.

The [2023 BMC Psychiatry abstract](https://pubmed.ncbi.nlm.nih.gov/38001423/) gives two estimates and four confidence limits that **match all six numbers in a 2009 Cochrane abstract**, including the numbers that disagree with the older review's own tables. The effect label changes from odds ratio to risk ratio. A [2026 review, PDF page 7](https://psychiatry-psychopharmacology.com/index.php/pub/article/download/3553/2274#page=7) attributes both risk ratios and all four limits to the 2023 paper.

| Escitalopram versus citalopram | Measure | Acute response comparison | Remission comparison |
|---|---|---|---|
| [2009 Cochrane abstract](https://www.cochrane.org/evidence/CD006532_escitalopram-versus-other-antidepressive-agents-depression) | OR | 0.67 (0.50–0.87) | 0.53 (0.30–0.93) |
| [2009 tables 1 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/), six trials | OR | 0.67 (0.50–0.89) | 0.57 (0.36–0.90) |
| [2023 abstract](https://pubmed.ncbi.nlm.nih.gov/38001423/) | RR | 0.67 (0.50–0.87) | 0.53 (0.30–0.93) |
| [2023 figures 2 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675869/), seven trials | RR | 0.84 (0.75–0.93) | 0.80 (0.66–0.96) |
| [2026 narrative review](https://doi.org/10.65801/pcp.3553), reference 30 | RR | 0.67 (0.50–0.87) | 0.53 (0.30–0.93) |

The tables and plots count failures. Lower values favour escitalopram. An odds ratio cannot simply be read as a risk ratio. For illustration, at a 60% comparator failure risk, an OR of 0.53 implies a treated risk of about 44%, while an RR of 0.53 implies about 32%. This example illustrates the scale difference. It does not convert the pooled result for these trials.

## Could adding one study explain the difference?

The [previous reconstruction](ESC4111.md) reproduces both 2023 figures from the printed counts. Remove Ou 2011 and the remaining six trials have 1,823 participants, the total in the older tables. Applying the older random-effects odds-ratio method to those six rows reproduces both 2009 table estimates and all four limits to the printed precision. Adding Ou gives 2,055 participants. Even keeping the odds-ratio method, the seven rows give 0.713 and 0.606. Neither explains the repeated pair.

This establishes the numerical match and the citation path. The 2023 paper cites Cochrane as reference 20. The 2026 paper cites both papers and explicitly links these estimates to the 2023 paper. We cannot tell how the numbers entered the abstracts or whether the writers consulted another source. The apparent treatment advantage over citalopram survives reconstruction. Its reported magnitude changes.

## How far did it travel?

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/38001423/citations?format=json&pageSize=1000) returned 35 records in the audit snapshot. Of 24 with PMC identifiers, 23 yielded public XML. All 23 had a matching reference, and 22 had a paragraph explicitly linked to that reference. We checked every paragraph in the 23 for both estimates and four limits in order. Only [PMC13720856](https://pmc.ncbi.nlm.nih.gov/articles/PMC13720856/) matched. Its matching paragraph links directly to reference 30.

This is a lower bound. Twelve records lacked usable XML, including PMID 40535689. The check misses paraphrases, partial reuse, changed precision, images and numbers split across paragraphs. It does not establish a guideline change or a population rate of citation errors.

For a medical evidence system, the three publications supply one traceable chain for these numbers. Recording the measure, event direction, trial set and location within each paper prevents a later summary from being counted as independent corroboration.

The [source check](escchain.py) pins the 23 citing XML files, the older review and the [2023 inputs](esc4111.py). It checks the citation links and reruns both reconstructions. Its optional cache uses the original PMC version names for the two reviews, the original figure filenames and an escforward subdirectory for citing XML.
