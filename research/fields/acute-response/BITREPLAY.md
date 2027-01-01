# Can the other patients in a batch change a breast cancer recommendation?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBITREPLAY.md). Please use public evidence only.

**Yes, in the released BITES example.** We kept every test record, the trained network and the training hazards fixed. We randomly divided the 686 test records into seven batches of 98 and repeated this 100 times. With the example's standardisation applied to each batch, **202 people received the opposite recommendation at least once** relative to scoring the whole cohort together. The median was 34 switches per partition, with a range of 19–48.

Using a fixed training reference instead gave zero changes between the whole cohort and the same batches. This control removes dependence on batch composition. It does not establish that the training reference gives better clinical decisions.

## First reproduce the paper

The [published example](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/examples/RGBSG_analyse.py#L9-L35) loads the Rotterdam training and GBSG test partitions separately. Its [loader](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/examples/data/RGBSG/RGBSG_utilis.py#L40-L51) fits the scaling to the partition it receives. Age, node count and two receptor readings therefore depend on the other records used to calculate means and standard deviations.

We replayed [checkpoint 307](https://github.com/sschrod/BITES/tree/2e176a4e651931bedf8bb96e6d99c16adc2729c2/examples/example_results/BITES_RGBSG/DEFAULT/checkpoint_000307) on the public benchmark. We obtained 572 of 686 positive recommendations (83.4%), 302 agreements with recorded treatment and a two-sided log-rank P of 0.0000159568. Both the recommendation rate and P round to the [BITES Table 1 values](https://pmc.ncbi.nlm.nih.gov/articles/PMC9235492/). Matching these aggregates does not establish identity with every unpublished prediction.

## A small change in the total hides 97 switches

The [source comparison](RGBINPUT.md) found the feature called grade matches tumour size. To simulate supplying the named input, we substituted the recorded histological grade coded 0, 1, 2 in the test set. We left the weights and training baseline hazards unchanged. This is an input mismatch experiment, not a model retrained on grade.

| Test input and scaling | Positive recommendations | No to yes | Yes to no | Agreement P |
|---|---:|---:|---:|---:|
| Size, test reference as released | 572 | — | — | 0.00001596 |
| Grade, test reference | 569 | 47 | 50 | 0.00000394 |
| Size, training reference | 499 | 3 | 76 | 0.00012925 |
| Grade, training reference | 489 | 30 | 113 | 0.00172552 |

Switches compare each row with the released example. Changing size to grade moved the predicted time difference for 331 people. The net recommendation count fell by three while 97 individual decisions changed. The [agreement statistic](GBAGREE.md) became more significant under a deliberate mismatch. It cannot adjudicate which input is correct or whether any switch helps patients.

## Which software carries the label?

* [DeepSurvK](https://github.com/arturomoncadatorres/deepsurvk/blob/7eea9cdae36a15019cb9ded3fc56074f1f1626f4/deepsurvk/datasets/__init__.py#L143-L152) and the BITES example both name the field grade.
* [CoxKAN](https://github.com/knottwill/CoxKAN/blob/66d978a1072600cda756a2459cb534355e5bef66/coxkan/datasets/deepsurv.py#L197-L219) calls it size. Its description places 20 mm in the middle category. The benchmark matches the lower category at exactly 20 mm, affecting 45 test records if re-encoding from that description.
* [pycox](https://github.com/havakv/pycox/blob/3eccdd7fd9844a060f50fdcc315659f33a2d2dc1/pycox/datasets/from_deepsurv.py#L97-L116) uses numerical names. This source comparison establishes no direction of copying.

## Verification and scope

The [checker](bitreplay.py) reads numerical tensor storage directly from the hash-pinned archive. It implements the [network](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/bites/model/BITES_base.py), arm-specific Breslow hazards and [nearest-to-50% survival time rule](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/bites/analyse/analyse_utils.py#L105-L137) in NumPy. It checks the multiset of test inputs, times and events before substituting grade in source order. Lower precision network arithmetic preserved all four full-cohort direction vectors.

All 700 random batches contained all encoded categories. We counted only strict sign reversals. Five of 68,600 batched predictions tied, none in the full-cohort table. The batch test varies the reference population supplied to preprocessing, not the inference minibatch after preprocessing. It is a deployment stress test. We have no evidence this research example was deployed or that these decisions were acted on.
