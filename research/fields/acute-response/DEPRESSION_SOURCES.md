# Which of the nine depression funding reversals survive source tracing?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDEPRESSION_SOURCES.md). Please use public evidence only.

The [review audit](DEPRESSION_PERSPECTIVE.md) recovered nine YES labels in [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7510122/). This second pass asks where each sign comes from. One trial reports the reversal directly, five comparisons have supporting arithmetic with qualifications, and three depend on unresolved inputs. This is a targeted audit of the nine positive flags. It cannot estimate false negatives or establish an alternative rate across all 92 rows.

## One direct comparison

**38, MIR.** The [trial economics chapter](https://www.ncbi.nlm.nih.gov/books/NBK533909/) gives net monetary benefit for adding mirtazapine at 52 weeks and £20,000 per QALY. The NHS and personal social services estimate is +£118 (95% CI −419 to 655), the societal estimate −£370 (−1199 to 459). The review's rounded societal inputs imply −£276. The sign replicates. Both intervals cross zero. These are uncertain point decisions.

## Five conditional reconstructions

**16, TREAD.** [Tables 35b and 41](https://njl-admin.nihr.ac.uk/document/download/2002239) give £1517 extra lost productivity (95% CI −9 to 3044) and £296 extra NHS cost. Their sum is exactly the review's £1813. At £30,000 and .014 QALYs the net goes from +£124 to −£1393. Adding two summary estimates does not reproduce a joint analysis. The NHS ratio of £20,834 already fails at £20,000.

**36, family meetings for dementia caregivers.** [Joling Tables 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3849827/) give adjusted extra cost €4149 per patient-caregiver pair. Removing €4017 informal care and €57 absenteeism gives €75 exactly. At €30,000/QALY the switch holds using either the displayed .04 QALY or the .02634 implied by €4149 divided by €157,534/QALY. Those two effects cannot agree through rounding alone. A ratio computed separately could differ. The caregiver-only analysis addresses a different beneficiary.

**39, online problem solving.** [Kolovos abstract](https://pubmed.ncbi.nlm.nih.gov/27155071/) confirms €1579 additional societal cost (95% CI −1395 to 4382) and a provider sensitivity analysis. With the review's −€38 provider cost and .01 QALY, net goes from +€338 to −€1279 at €30,000. The provider cost and exact gain remain unverified. A mental healthcare provider covers fewer services than a whole health system.

**89–90, online CBT and problem solving.** [Warmerdam Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3057305/) gives direct medical costs of €958 and €888 versus €490 waiting list. Differences are €468 and €398, versus €455 and €405 in the review. Total cost differences match at €256 and €147. At .01 QALY and €30,000, both versions change the decision. The first societal margin is only €44. The primary study reports median ratios, so dividing costs by those ratios need not recover mean gains. Both comparisons share the waiting list.

## Three unresolved favourable reversals

**85, post-stroke depressive symptoms.** [Van Eeden Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4696099/) assigns **−€1281.40** to healthcare costs in the symptom analysis and **+€1281.40** in the QALY analysis. The other three paired scenarios keep costs identical across outcomes. Table 2 healthcare subtotals give €3771.30 − €5055.30 = −€1284. The authors' narrative and bootstrap quadrants support the positive QALY entry. Choosing the negative entry solely because it fits the raw subtotal would ignore that conflict.

At €40,000 and .01 QALY the healthcare net is either +€1681.40 or −€881.40. The societal net is +€2312.60. Only the positive cost produces the review's switch. This holds across the full ordinary rounding range for the health gain. The decision depends on which cost model was fitted and whether the same observations and adjustments entered both analyses.

**69–70, Japanese combination treatment model.** The [Sado abstract](https://doi.org/10.1080/00048670902873664) gives severe and moderate gains of .08 and .04, healthcare ratios of ¥268,550 and ¥537,100, and negative societal ratios. The review uses .08 and .03, ¥342,638 and ¥913,700 and a threshold printed as 30,000. The primary pairs each imply approximately ¥21,484 incremental cost versus ¥27,411 in the review. Recalculation or a different scenario is possible. The abstract does not resolve the threshold.

At any yen threshold above ¥913,700 both versions favour treatment from both perspectives. For scale, a [contemporary international survey](https://doi.org/10.1002/hec.1481) estimated Japanese willingness to pay at ¥5 million per QALY. This is a sensitivity scenario, neither an official rule nor proof of what the authors used. Treating 30,000 as yen gives both reversals. Applying it as euros to the review's own euro ratios gives neither.

## Verification

[Python](depression_sources.py) compares hash-checked review XML with the original Joling, van Eeden and Warmerdam tables. [Lean](DepressionSources.lean) checks the stroke sign decision under rounding, the dyad ratio discrepancy and the Japanese sufficient threshold. The other sources were checked manually at the level indicated. No patient-level regressions were rerun.

[Check the 82 negative labels and the excluded comparison](DEPRESSION_NEGATIVES.md)
