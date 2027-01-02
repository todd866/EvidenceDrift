# A liver cancer score that works without cancer

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHOLDSERIES.md). Please use public evidence only.

A simple score trained to distinguish liver cancer from general controls scored 0.995 AUC against one outside control group. **Replacing every cancer case with a noncancer sample from the cancer hospital gave 0.995 again.** The published eight-marker score survived the same challenge much better.

## Change one side at a time

We trained the [nine linear scores](CROSSCANCER.md) on GSE106817 (A) after excluding all 135 profiles matching GSE113486 (B). The liver score used 74 hepatocellular carcinoma (HCC) and 2,715 noncancer samples. For GSE113740 (C) we excluded profiles matching A and accessions found in B. Removing all B and C matches from A instead would leave just three HCC training samples. These are profile checks, with no guarantee of independent donors or laboratories.

Each row uses the same 234 C samples titled HCC. Higher scores predict HCC. The last column replaces the positives with the 270 noncancer samples from group 1, keeping the original score.

| C comparator | n | Our score | After subtracting shared direction | Published liver index | Our score with no cancer cases |
|---|---:|---:|---:|---:|---:|
| Non-cancer 1 |270|.5265|.8300|.9965|—|
| Non-cancer 2 |298|.9866|.9745|.9967|.9871|
| Non-cancer 3 |210|.9949|.9348|.9978|.9953|
| Cirrhosis |93|.8543|.9504|.9786|.8472|
| Chronic hepatitis |46|.8052|.9170|.9824|.8046|

[Yamamoto et al., Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6996324/) identify group 1 with the same NCC biobank as HCC (−20 °C), groups 2 and 3 with NCGG and Yokohama Minoru Clinic (−80 °C). We use only numbered control titles, excluding ambiguous extra samples. The published groups 2 and 3 each number 345 before filtering, while the matrix has 344 and 272 explicitly numbered titles. Site, storage, recruitment and disease mix vary together. This comparison cannot isolate their contributions.

The [published equation](FOURCODES.md) ranked group 1 over groups 2 and 3 at .745 and .574 with cancer absent. It still separated HCC from group 1 extremely well. Its development data are included here. Our negative control exposes a failure of our own simple model and an opportunity for misleading validation. It supplies no evidence of wrongdoing.

## Does removing the shared direction help elsewhere?

On B, each target had 40 samples against 320 from the other eight cancers, or against the same 100 general controls. We used the nine original classes fixed before exclusions. Across targets, mean AUC against other cancers increased from .557 to .759. All nine point estimates rose. Against general controls the mean fell from .988 to .724. For pancreas it fell from .980 to .288.

| Target vs other eight | Original | Residual |
|---|---:|---:|
| Breast |.721|.896|
| Colorectal |.679|.683|
| Esophageal |.574|.818|
| Gastric |.673|.870|
| Liver |.427|.648|
| Lung |.654|.818|
| Ovarian |.354|.768|
| Pancreatic |.372|.699|
| Sarcoma |.559|.628|

The mean change was +.202 (paired bootstrap percentile interval +.180 to +.225, 2,000 resamples within cancer labels using the same draws across tasks). Colorectal change alone spanned zero. This measures sampling variation conditional on fitted scores and exchangeable rows within classes. It omits training, site and exploratory selection uncertainty. Both series were previously examined. The B ovarian label includes borderline samples under A's annotation. Neither experiment estimates clinical benefit.

[Replay](holdseries.py) takes the three compressed series matrices in [A, B, C order](SERUMLINKS.md) and the [platform annotation](FOURCODES.md) as fourth argument. It checks input hashes and uses the adjacent serumlinks.py reader. The score projection subtracts the component along the sum of the other eight unit weight vectors before scoring. No sign was flipped after testing.
