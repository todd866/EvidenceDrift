# How did one ambiguous control become evidence for two cell types?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTATCONTROL.md). Please use public evidence only.

A [2012 BMC Cancer paper](https://doi.org/10.1186/1471-2407-12-409) cites reference 6 twice for the proposition that simvastatin spares both normal airway epithelial cells and fibroblasts. In the cited study, **the two cell descriptions conflict within the account of a single assay**. We could not identify two separately documented normal-cell results supporting that sentence.

## Check the control before counting the evidence

This issue is separate from the [gel match in Figure 1](STATGEL.md) that prompted our audit. Even if a replacement gel were supplied, the discrepancy in Figure 2 would remain.

* [Spampanato et al., Materials and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3584570/) list human small-airway epithelial cells (SAEC). The methods contain no mention of fibroblasts.
* The [Figure 2 image](https://pmc-oa-opendata.s3.amazonaws.com/PMC3584570.1/IJO-40-04-0935-g01.jpg) labels the normal comparison SAEC. Its peroxide positive control also uses SAEC. A positive control checks whether the assay can detect a response. It adds no second normal cell type.
* On [PDF page 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC3584570.1/PMC3584570.1.pdf#page=4) the legend calls the normal comparison a fibroblast. The Results refer to fibroblasts after two days and to SAEC after 72 hours. The [Discussion on page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC3584570.1/PMC3584570.1.pdf#page=6) again describes fibroblasts.

A naming or editing error could explain the conflict. The record does not establish which culture was photographed. Even an authenticated lack of staining at a particular time would address that endpoint in those cells, a much narrower claim than absence of harm to healthy cells generally.

## Where the distinction travelled

| Citing paper | How the source is used |
|---|---|
| [BMC Cancer, reference 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522038/) | Both cell types appear together in two passages. The authors use the finding to support a rationale for repurposing. |
| [Molecular Neurobiology, reference 52](https://pmc.ncbi.nlm.nih.gov/articles/PMC3779518/) | Identifies the airway comparator and questions how general the response is at the tested concentration. |
| [Current Oncology Reports, reference 40](https://pmc.ncbi.nlm.nih.gov/articles/PMC9922479/) | Extends the inference to healthy cells generally, with qualifying language. |
| [Frontiers in Oncology, reference 59](https://pmc.ncbi.nlm.nih.gov/articles/PMC10473877/) | Uses the source in a discussion of apoptosis mechanisms. We found no contribution from this cell experiment to the pooled clinical effect estimate. |

[Separate breast-cell research](https://doi.org/10.1007/s10637-020-01046-6) reported that at 3 µM the non-tumorigenic MCF10A culture stopped expanding while MCF7 counts changed less. Cell counts, apoptosis staining and drug concentrations differ across studies. This illustrates why a general claim of sparing healthy cells needs its own evidence.

## What the screen covers

The [Europe PMC citation index](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/22134829/citations?format=json&pageSize=1000) returned 143 records on 2 January 2027 Perth time. After setting aside three preprints, 90 of 140 MED records had PMC IDs. We retrieved 84 version-one XML files. The [checker](statcontrol.py) pins those IDs and finds an explicit paragraph cross-reference in 79. Four had a linked paragraph mentioning airway, three mentioned fibroblasts and only the BMC Cancer paper had both terms together. We read the relevant passages to check attribution. Terms in a paragraph can refer to another study.

This limited screen cannot establish the incidence of citation errors, editorial intent, patient harm or a change to treatment guidelines. No individual clinical records were used.
