# Where does early coastal coverage disappear from the hub map?

> **Working reanalysis · open for review.** AI-assisted geographic audit of published summaries. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ancient%20coastal%20coverage). Regional shoreline histories and dated samples from Arabia and the Gulf would improve this comparison.

[Which early near-shore genomes were already published?](HUBARCHIVE.md)

**All eight ancient groups within 100 km of a modelled shore that received ancestry estimates passed the 75% cutoff.** The gap that matters for early human expansion was already present in the starting list. Of 14 groups older than 20,000 years, none lies within even 200 km of a shore in our age-adjusted scenarios.

We previously showed that [estimating ancestry can remove comparisons in a simulation](HUBLINK.md). Here the observed losses at that cutoff were concentrated inland. This weakens one proposed explanation for poor coastal coverage. It leaves open how much information was lost through preservation, discovery, DNA recovery and earlier study selection. These data cannot separate those processes.

![Age versus modelled shoreline distance for 78 ancient groups. Two external comparisons in southern Iberia and Crimea occupy an older near-shore region empty in the workbook.](hubcoast.png)

## From the starting list to the ancestry map

We linked [Vallini et al.](https://doi.org/10.1038/s41467-024-46161-7) [workbook tables 1, 2 and 11](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx). Entries show the number within 100 km divided by the total at that stage. The last column requires at least 75% estimated western ancestry.

| Sample | Listed | Ancestry estimated | Passed cutoff |
|---|---:|---:|---:|
| Ancient groups | 9/78 | 8/66 | 8/54 |
| Records assigned to those groups | 41/369 | 37/350 | 37/288 |
| Groups older than 10,000 years | 3/24 | 2/14 | 2/11 |
| Groups older than 20,000 years | 0/14 | 0/8 | 0/6 |
| Modern groups | 47/136 | 16/45 | 13/27 |

Taforalt in Morocco is the one near-shore ancient group lost before Table 11. The other eight consist of Continenza in Italy and seven groups in the Levant. The oldest of these eight is the Natufian group at 12,700 years. The nearest of the twelve groups lost at the cutoff lies about 407 km from a modelled shore. For an illustrative southern window of 10–30° N and 40–75° E, Table 2 contains zero ancient and four modern groups. None of those four modern groups reaches the final column. See the [earlier analysis of southern coverage](HUBSOUTH.md) for the ancestry-screening rationale.

These are nested samples. Record counts give larger cemeteries more weight and apply the group's eligibility to each member. For distance we used the date and position in each record separately, then repeated the analysis using group means from Table 2. Table 11 omissions include reference genomes and groups outside the study's intended comparison. Absence from the estimates alone gives no reason to infer an inappropriate exclusion.

## Two checks outside the workbook

* [Malalmuerzo](https://www.nature.com/articles/s41559-023-01987-0) in southern Iberia, about 23,000 years old, is roughly 78 km from the modelled Mediterranean shore using the [published site location](https://www.paleofloraiberica.org/wp-content/uploads/2023/02/VOLUMEN-2-PLEISTOCENO-III.pdf#page=21).
* [Buran-Kaya III](https://www.nature.com/articles/s41559-023-02211-9) in Crimea has genomes around 36,000–37,000 years old. Using the [site location](https://www.sciencedirect.com/science/article/abs/pii/S0305440314004737) and a 37,000-year scenario, the model puts it about 39 km from Black Sea water. That estimate depends on treating the basin as water with the assumed level. Local Black Sea history is especially uncertain.

These are deliberately chosen examples of older genomes near water. They show why the empty part of the plot cannot be extended to the full archaeological record. Neither demonstrates a maritime economy, establishes eligibility for this study, or directly samples the proposed 70,000–45,000-year [Southwest Asian hub](OOAHUB.md). Coordinates locate remains. They tell us little about where parents lived or who taught whom.

## How much does shoreline choice matter?

We interpolated the [Spratt and Lisiecki global stack](https://cp.copernicus.org/articles/12/1079/2016/) at each age, rounded to the nearest 10 metres and thresholded the [GMT six-arcminute relief grid](https://oceania.generic-mapping-tools.org/server/earth/earth_relief/earth_relief_06m_p.grd). We used eight-neighbour connections to ocean, Mediterranean, Red Sea and Black Sea seed cells, measuring great-circle distance to the nearest water-side edge cell centre. Modern rows use zero metres. This is a coarse screen with cells about 11 km high. It cannot resolve local sea levels, ice sheets, sedimentation, land motion, travel costs or narrow channels.

* With the central curve, the cutoff removes no ancient group at 25, 50, 100 or 200 km. With the lower and upper published curves this still holds at 100 and 200 km. The curves describe uncertainty in the global stack, not confidence limits for local distances.
* Without a separate Black Sea seed the 100 km ancient group counts are unchanged. The record count falls by one at every stage. For groups older than 20,000 years, the nearest central distance shifts from about 226 to 256 km.
* Using today's sea level throughout puts Yana within 100 km. It fails the ancestry cutoff. Using the age-specific central level puts it about 671 km away. A present-day map would give a different answer about the cutoff.

Run `sh replay_hubcoast.sh` here with curl, uv and elan. The [replay](replay_hubcoast.sh) fetches public inputs and checks the [report](hubcoast.txt), chart, [tests](test_hubcoast.py) and [Lean proof](HubCoast.lean). [Python](hubcoast.py) computes the geography. Lean checks the conditional retention arithmetic and why further filtering cannot fill an initially empty category.
