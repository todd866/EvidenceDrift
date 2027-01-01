# Who gets called over, and who gets hurt?

> **Working analysis · open for review.** AI-assisted reanalysis of aggregate injury counts and a comparison with playback experiments. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Macaque%20trauma). Especially useful would be observations linking access, displacement and injury site in the same encounter.
[Follow-up using individual trials](GRUNTCHOICE.md) finds that four of ten first approaching the food call ate elsewhere first. The contrast with other calls is uncertain.


Imagine two equally productive feeding places. You know both locations. A call at one can still change your choice if it changes your expectations about company, access, protection or the cost of refusing someone. This gives a listener an economic reason to care about identity even when a signal supplies no new map of the food.

In a [captive chimpanzee experiment](https://pubmed.ncbi.nlm.nih.gov/34351528/), listeners preferentially approached the source of food grunts first at two familiar, equivalent food sites. The authors suggest that listeners may approach even without intending to feed. In a separate [field experiment](https://www.sciencedirect.com/science/article/pii/S0003347213003813), feeding males heard simulated arrivals. Friendship and how far the arriving animal outranked the feeder mattered for calling. Only 24% of trials elicited a food call.

These experiments capture different sides of an encounter. Neither tracks a complete exchange. Attraction to company alone could explain approach. A higher-ranking arrival might elicit appeasement, and a friend might be actively recruited. The same sound could serve both purposes. A tolerated approach, a portion handed over and a seizure could each teach the recipient something about future access. Even an unintended action can supply a cue.

## The cost of company

[Many rhesus pairs recorded grooming also had recorded aggression](MACAQUEPAIRS.md). Could the burden of injury be concentrated even if the group frequency of aggression tells us little about harm?

A [six-group captive rhesus study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6884145/) recorded 1,956 injuries across 508 subjects with twice-weekly inspections. Its authors found the anticipated positive association of aggression with trauma in only two of 20 weekly analyses. Those analyses share outcomes and animals. Counting them as independent replications would overstate the evidence. The earlier pair study comes from the same centre and may overlap. We cannot join the records by animal or encounter.

I divided observed injuries by the authors' expected counts based on group composition in Table 3. Each column below divides one such quotient by another. Y denotes males aged 3–4, M males aged 5 or older and F females aged 3 or older. The female comparison mixes ages.

| Group | Y/F | M/F | Y/M | Y injuries to exclude for Y/F ≤ 1 |
|---|---:|---:|---:|---:|
| A | 2.21 | 2.25 | 0.98 | 24 |
| B | 2.50 | 2.17 | 1.15 | 65 |
| C | 1.75 | 0.69 | 2.55 | 46 |
| D | 4.00 | 2.10 | 1.91 | 37 |
| E | 2.27 | 1.84 | 1.23 | 83 |
| F | 1.48 | 1.93 | 0.77 | 22 |

**Young males carried more injuries relative to representation than females in all six groups.** Against older males the direction changed twice. The article reports five groups with excess young male trauma under its own criterion. Here we count directions of pairwise contrasts without a significance threshold. The directions survive moving each expected count by half a unit in its last printed decimal place.

Young males accounted for 519 injuries against 313.3 expected. Females accounted for 1,078 against 1,388.5. Holding the printed composition ratios fixed, excluding 276 young male injuries suffices to erase the pooled contrast. Erasing it everywhere takes 277 distributed as above. For each group subtract the whole part of female injuries times expected Y divided by expected F from observed Y. Dropping female injuries would only raise the cost.

* Even if young males received all 34 crush or bruise injuries, removing that category would leave the contrast in at least five groups. The cheapest two reversals together cost 46.
* The 455 abrasions could erase all six contrasts under some allocations. They could also fall entirely outside young males. Of 513 punctures, anywhere from zero to 513 could belong to young males given these margins alone. These are arithmetic possibilities, with no probabilities assigned.

These are repeated injury counts. Time present, repeat victims, exposure to contests and detection can all move the ratios. The published totals cannot establish who initiated aggression, how many distinct animals were injured, or which injuries involved the brow. Table 2 classifies the crush or bruise category as minor. Using that category as a count of dangerous head impacts would be especially misleading.

## What might carry over to a lost shoreline?

At a predictable landing, a return call could bring helpers, claimants and potential rivals to the same catch. Repeated distribution could increase meetings while accepted claims reduce the cost of each meeting. A few people with contested access could still bear much of the harm. That combination could leave very busy exchange networks, frequent challenges and little skeletal evidence of either. It could also leave a few repeatedly injured people. Both histories deserve room in a reconstruction.

The informative sequence would follow a known resource through the arrival of a particular partner, approach or avoidance, actual possession, intervention by others and later returns. Compare the same pair when one controls access and when both can feed independently. Record bodily impacts separately by site and severity. [Partner weighting](PANWEIGHT.md) matters whenever a few relationships dominate the count. The current evidence leaves open whether control of food drove the evolution of communication, whether comparable arrangements existed on early coasts and whether facial structure affected injury.

## Replay

Run `sh replay_macaquetrauma.sh` here with Python 3 and Lean 4.36.0. [Source](macaquetrauma.py) uses the printed Table 3 counts and Results totals from [PMC6884145 version 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6884145.1/PMC6884145.1.txt), SHA-256 `71113526bb794380658815771308c03961b53eac6b981c8f1730753605e86320`. [Output](macaquetrauma.txt) marks pooled counts with an asterisk. [Tests](test_macaquetrauma.py) check totals, rounding, cutoffs and overlap bounds. [Lean](MacaqueTrauma.lean) checks the six-group lower bound and pooled cutoff conditional on the printed inputs. [Replay script](replay_macaquetrauma.sh) compares output byte for byte.
