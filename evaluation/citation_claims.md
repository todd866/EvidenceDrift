# When the abstract gets copied correctly

A [mouse study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4185215/) reported no bone metastases with metformin alone and none at either dose of metformin plus simvastatin. The abstract lists bone metastasis alongside several outcomes for which it describes the combination as superior to either drug alone. The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/25122066/) also carries that comparison.

The combination could outperform metformin overall. It cannot improve on **zero observed cases** on that particular incidence endpoint. The data leave the underlying risks uncertain. This issue remains even if [the repeated radiographs](radiographs.md) are entirely a figure assembly error.

## Two later statements preserve the ambiguity

- A [2016 review, reference 42](https://pmc.ncbi.nlm.nih.gov/articles/PMC4869570/), repeats the comparison across a list including bone metastasis.
- The [introduction of a 2020 human cohort study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7131852/) also includes spread to bone in a list of preclinical advantages over either drug. Reference 10 is the mouse study. [Reference 11](https://pubmed.ncbi.nlm.nih.gov/25403419/) examined biochemical recurrence after surgery in men. It supplies no second mouse comparison.

We asked Gemini to assess the 2016 sentence against the abstract. It judged the paraphrase supported. A separate assessment with the animal Results identified the zero versus zero comparison. The prompts differed as well as the available text. This is a worked example of how an abstract-only audit can miss a problem. It gives no model accuracy estimate.

## Two changes introduced during citation

A [2015 review, reference 86](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2015.00165/full) describes inhibition of both AKT and AMPKα activity. The source reports increased AMPKα activity. Phosphorylation at an inhibitory site fell while phosphorylation at an activating site rose. The direction depends on exactly which quantity the sentence names.

A [2018 paper, Discussion, references 20 and 21](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0191805) describes a viability and cell-cycle result in patients. [Reference 20](https://pubmed.ncbi.nlm.nih.gov/25122066/) used cells and mice. [Reference 21](https://www.nature.com/articles/cddis2014500) studied cell death and cell-cycle arrest in cultured cells. Neither reports that result in treated patients. A wording slip could explain the substitution. The same discussion leads to a separate question about [what statistical adjustment reveals about drug interactions](interaction.md).

## How far we looked

The [Europe PMC citation list](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/25122066/citations?format=json&pageSize=1000) returned 58 PubMed records on 28 December 2026 UTC. We found open XML for 33 and located the reference in all 33, with 54 citation locations. Three papers linked only through a range. Twenty-five had no PMC identifier in the metadata we retrieved. We did not score those as clean.

Two AI systems checked the four statements above using source passages. No person has verified them for the project. These are selected examples. The screen cannot establish a field-wide error rate or determine whether any clinical decision changed.
