# Can the seals at Klasies River date a visit?

> **Working reanalysis · open for review.** AI-assisted comparison of two accounts of the DC member in Cave 1B. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=DC%20seal%20counts). A specimen crosswalk with element, fusion, layer and modification would resolve several questions.

**Cape fur seals occur in both MSA II divisions. The published counts allow all 15 unfused seal bones to come from just one division, either one.** The site offers evidence of recurring access to coastal resources, while the timing of that access remains much less certain. The dates discussed for neighbouring caves in the [article](https://doi.org/10.1016/j.quaint.2025.109781) do not date a particular seal meal to 100,000 years ago.

## One attractive explanation fails across the collection

[Thesis Tables 6 and 7](https://hdl.handle.net/10539/35709) list 61 seal specimens and six loose seal teeth. [Article Table 3](https://wiredspace.wits.ac.za/server/api/core/bitstreams/d7cb1f8c-b5ea-4183-a06d-0293752e0667/content#page=8) lists 55 seal specimens representing at least three animals. Could subtracting loose teeth account for the difference between reports?

I paired all 45 categories in printed order, allowing broader names in the article. **Of 18 categories with loose teeth, only the seal matches that subtraction.** For example, 36 grysbok/steenbok specimens include four teeth in the thesis and the article still lists 36. Medium mammal counts fall from 243 to 215 with only 13 loose teeth listed. Teeth alone cannot reconcile the tables. The calculation leaves open what changed for seals specifically.

The thesis rows sum to 1,291. Removing all 102 loose teeth predicts 1,189. Article rows sum to 352 upper and 847 lower, giving 1,199 as in Table 2. Table 3 prints 1,197 in the grand total cell. I used the row sums. Reclassification, sample changes and transcription remain possible. These accounts overlap and should not be counted as independent finds.

## How old were the seals?

In thesis Table 9, 15 of 64 carnivore long bones were unfused. Only ten of 71 carnivore specimens in Table 6 are outside the seal category. If each scored bone maps to a distinct specimen in that inventory, **5 to 15** unfused bones must be seals. The article explicitly assigns 15 to seals in section 5.6. Its upper and lower seal counts of 17 and 38 each accommodate all 15. Those bounds use counts alone.

The thesis discussion on printed page 98 describes subadults and adults and considers scavenging stranded animals. The article draws on young animals across several species to suggest warm-season use, assuming predominantly human accumulation. Its Table 11 gives a November–December birth peak for seals. A December birth plus one month gives January, plus seven gives July. These are calendar examples. Establishing plausible ages requires knowing which bone ends remained unfused and their growth timetable. Multiple fragments may belong to one animal.

The article reports 313 specimens with butchery marks overall and discusses other accumulators including brown hyenas. Those totals alone allow zero overlap with the 15 unfused seal bones. This uncertainty applies equally to claims of winter and summer collections. The [shell calibration](SHELLCLOCK.md) addresses another seasonal indicator in its own contexts.

A group that shared a stranded seal on the beach could leave few bones in a cave. A few people transporting portions could leave many. Even a secure date and human processing marks would leave open who was present, who received food and [what witnesses could learn](MISSEDSHARE.md).

## Reproduce

Run `sh replay_sealvisits.sh` here with curl, uv and elan. The [replay](replay_sealvisits.sh) fetches both Wits PDFs or accepts a directory containing the article as `p` and thesis as `th`. The [parser](sealvisits.py) verifies both hashes, extracts counts and uses a manual dental row mapping. See the [row comparison](sealvisits.txt), [tests](test_sealvisits.py) and [Lean bound](SealVisits.lean). No specimen identities are inferred.
