# Reconstructing life beyond the surviving record

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2FHISTORY.md). Please use public evidence only.

## The history I would use as a starting point

I would reconstruct a **network of intermittently connected populations**, with centres of activity shifting among productive coasts, estuaries, lakes, rivers and inland refuges. Different communities could preserve different parts of a technology. Repeated contact could put those parts together again. This account can accommodate durable coastal traditions, significant inland innovations and dispersal in several directions. The strongest reason for preferring it is that several kinds of evidence point to recurrent connections while each has a different way of losing the past.

I would give sheltered, productive margins more weight than their exposed archaeological footprint alone suggests. A good landing, predictable tides, several food sources and repeat returns can make it worthwhile to remember a calendar, maintain equipment, pool risk and defend access. A small crew may need one person to make a quick decision at sea while relying on several specialists to decide when to leave. Food storage and control of landing places can sustain very different distributions of power under otherwise similar conditions. This is a proposed social mechanism. The remaining deposits do not preserve a crew's decision rules.

The strongest alternative within this account is that **inland and coastal waters supplied much the same advantages**. Dependence on aquatic resources travels better across the recorded forager regions than a shoreline distance band for several outcomes. I place less weight on one coast continuously supplying the whole interior. The surviving genetic comparisons give no directional migration series for those missing shores. A fully lost source remains possible. Choosing it over a network would require stronger assumptions about the direction and persistence of dispersal.

Explore three assumptions by downloading the HTML file and opening it locally. Change how societies enter an archive, the relative cost of different loads on a jaw and what happened in societies with missing assault ratings. Each comparison uses its own evidence.

This is a qualitative ranking. I have no numerical posterior over human origins. The evidence below is too heterogeneous for a common sampling likelihood.

## One estuary over three timescales

Imagine a sheltered estuary with a short tidal window, a freshwater stream and a dry ridge above the flood line. This is a reconstruction of a possible way of life. The details are choices for the example. No excavated site supplies this whole story.

**A day.** Some households leave to gather shellfish while others stay on the ridge to process food, look after children and repair gear. People who know the channel decide when the party must turn back. A person learning the route needs to see it under several tides. Even if everyone uses the same simple stone tool, losing the people who know the channel could interrupt the harvest. This much of the argument works on foot. Watercraft would add further dependencies on materials, repair skills and coordinated departures.

**A season.** When the harvest fails, relatives upriver take in some of the households. The obligation to reciprocate gives them a claim on the next abundant catch. There are at least two ways this arrangement could persist. Families might maintain access by honouring debts in public and accepting compensation for breaches. A family controlling the only safe landing might instead demand a share in exchange for access. Both arrangements could produce a large communal deposit. They imply different answers to who can refuse a trip, who eats during a shortage and who intervenes in a fight.

**Several generations.** As the channel shifts, the gathering place moves. People carry knowledge of tides and obligations to relatives with them. A new settlement upriver might inherit the system of reciprocal claims long after it abandons shellfish gathering. Flood the old landing and preserve the ridge. An excavator could correctly reconstruct tool production on the ridge and still locate the centre of coordination in the wrong place.

Now reverse the direction. An established upriver network could have supplied the labour and trust that made seasonal harvesting viable. In that history the shore intensifies an existing capacity. In the first history it helps generate one. I give the most weight to **feedback across repeated moves** because skills and obligations can travel in both directions and the useful location can change each season. That judgement depends on repeated contact. With rare crossings, durable stores and a bottleneck at a single landing, I would give a persistent coastal centre substantially more weight. The shell density alone does little to choose between these histories.

## What connects the evidence?

| Process in the world | Surviving trace | What can go missing |
|---|---|---|
| A landing place attracts repeated visits, or people make it more productive | Shell deposits, modified beaches, gear | Shoreline processing, seasons away, labour and maintenance |
| Groups exchange skills or people | Similar tools, shared variants | Whether skills or people moved first, vanished source settlements |
| Authority shifts between crews, households and councils | Ethnographic codes for leaders or social class | Who actually decided in a storm, a shortage or a dispute |
| Reputation deters some challenges and escalates others | Sanctions, reported assaults, skeletal trauma | Disputes settled without blows, victims who died elsewhere and uninjured contacts |
| Growth, food processing and occasional trauma load the face | Adult geometry, healed damage and mechanical response | Forces during growth, missed impacts, survival and reproductive consequences |

The [facial project](face/README.md) sits on the last three rows. One cross-cultural coding finds that 17 of 21 societies prescribing revenge with data on local norms reject local violence. Another finds eight of sixteen. A code can reward redress in a narrow setting while restraining everyday aggression. Politics changes opportunities for violence, access to food and technology. All three can affect what reaches the skeleton. At the same time inherited development, nutrition and mechanical loading constrain what faces can become. The same adult phenotype could follow several routes. A social code can also change much faster than an inherited form. A convincing reconstruction has to keep those clocks separate.

## Quantifying how much the record can hide

**Loss of a whole habitat.** Two different histories on a drowned shelf with identical surviving consequences elsewhere have identical likelihood under every observation model that only sees those consequences. [Lean](face/Histories.lean) records that limiting case. No number of extra observations of the unchanged interior will rank them. Their relative plausibility comes from background knowledge about ecology, migration and preservation. If we posit descendants or transported tools, we have added a transmission mechanism with its own chance of survival. Even then a record of total population and total exchanges can preserve the extent of contact while losing the direction of net movement. The exchange theorem constructs this reversal for every positive flow difference. It does not assume that actual genomes retain only those totals.

**Loss of the fastest accumulating deposits.** I recalculated the 15 [Farasan Table 2](https://doi.org/10.1371/journal.pone.0217596) rates from depth and modelled duration. All round correctly. The paragraph describing the table assigns 0.24–1.29 and mean 0.66 to shoreline sites. Those numbers belong to the five post-shore rows. The subsequent interpretation uses the faster shoreline group. The slip leaves the contrast in place.

| Shoreline subset versus five post-shore deposits | Ratio of means | Ratio of medians | Ratio of summed depth per summed duration |
|---|---:|---:|---:|
| All ten | 6.37 | 1.39 | 3.23 |
| Seven peak and main | 8.93 | 9.53 | 4.69 |
| Three lower | 0.40 | 0.52 | 0.52 |
| Without the fastest two | 2.63 | 1.04 | 2.44 |

The first column weights sites equally, the second describes the middle site, the third weights site durations. Removing two rapid accumulations nearly erases the median contrast. If only three of ten shoreline sites survived, enumerating all 120 combinations leaves 100 with a higher mean and only 80 with a higher median. Actual erosion is spatially selective. These counts give sensitivities, with no assumption that the combinations were equally likely. The earlier and later deposits differ in age as well as position. Depth is a poor direct currency for calories, population or hierarchy. [Calculation](ecology/shore_loss.py).

**Loss from the ethnographic sample.** In [339 records](ecology/SELECTION.md), specialist occupations occur in 40/93 near and 40/246 farther from the present shore. Splitting the 26.75 percentage point difference symmetrically gives 23.23 points from the different proportions of primarily aquatic economies and 3.52 from differences within the two economic categories. The first term weights differences in category shares by the average of each category's two specialization rates. The second weights rate differences by average shares. A coastal effect operating through aquatic reliance would appear in the first term.

[Inverting inclusion odds](ecology/hidden.py) reveals a separate uncertainty. If a specialist society is half as likely to enter the near-shore record as a nonspecialist there, the inferred near share rises from 43% to 60%. If it is twice as likely, the share falls to 27%. Holding the farther sample fixed, a relative inclusion ratio of 206/53 erases the difference. These are hypothetical selection ratios. All scenarios. Nothing here estimates prehistoric prevalence from modern societies.

## How I weight the reconstructions

* **Strongest support** goes to repeated use of productive margins and the loss of some of that activity from the record. [PP13B](ecology/COAST.md) and Farasan give different, complementary reasons. Neither establishes the political form of the occupants.
* **Plausible but indirect** is a feedback between demanding tasks, social learning, reputation and flexible authority. The [Sahul calculations](ecology/COAST.md) illustrate a payoff to timing. The [social records](face/SOCIETY.md) suggest local sanctions convey more information about reported individual assaults than a count of levels of government.
* **Still open** are where these capacities first developed, the size of any lost coastal population, and whether fighting shaped the face more than diet or correlated development. The [genetic history](diversity/README.md) and [facial evidence](face/EVIDENCE.md) constrain different scales. Agreement between them cannot be assumed.

These comparisons weight evidence by how directly it measures the process, how much the conclusion moves with plausible reconstruction choices, and whether the same people or records have been counted twice. They do not award an explanation extra weight simply because a competitor has a reporting error.
