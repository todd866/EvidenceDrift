# Can two fields share a model?

Imagine two experiments requesting five groups of five animals. One lab has 25 eligible animals, the other has 26. Both plans fit. Ask for one more animal and the answers diverge.

The [rat allocation audit](wound_allocation.md) gives a real example of a missing denominator. The two labs here are a **constructed test**. They let us ask precisely which parts of an experiment can be described by the same mathematics as an inventory system.

## What can we throw away?

Write the state as a capacity and a list of planned group sizes. Assume every assignment requires a fresh subject, all subjects are interchangeable for this question and capacity stays fixed.

| What we retain | Does the plan fit now? | Will it fit after any specified sequence of new requests? |
|---|---|---|
| Group sizes alone | Cannot always tell | Cannot always tell |
| A single yes or no about current feasibility | Yes | Cannot always tell |
| Capacity minus total assignments | Yes | Yes |

The last row compresses a list of arbitrary length to one integer. Adding a group of size k reduces that integer by k. You can update the whole plan and then compute the balance, or update the balance directly. [Lean verifies the agreement for every finite sequence](../lean/ClaimTransport.lean#L130) and [the failure of the yes-or-no report after one request](../lean/ClaimTransport.lean#L142).

Change the problem and the result can fail. Suppose six animals are left, but a new group needs four of a particular genotype. Two inventories with balances of six can disagree on eligibility. The balance still answers the old question perfectly.

## The trap in comparing fields

If two states look identical in a report but give opposite answers, no function of that report alone can always answer correctly. Conversely, if the answer agrees across all states with the same report, an exact answer exists on the observed reports. This is [`exact_iff`](../lean/ClaimTransport.lean#L11). It says nothing about the cost of computing the answer.

A single such collision can make unrelated fields look mathematically equivalent. Pick two states with identical reports, one giving yes and the other no. For **any** binary question in the other field, choose the first state whenever the answer is yes and the second whenever it is no. Convert every observation to the same constant. The diagram agrees everywhere. The construction had to know the answer in advance.

[`arbitraryBinaryBridge`](../lean/ClaimTransport.lean#L92) proves that this trick always works given such a pair. [`transport`](../lean/ClaimTransport.lean#L26) can transfer a logical impossibility through that mapping. Neither establishes a shared physical mechanism.

## Make the comparison predict something

Specify the state mapping, observation mapping and action mapping before testing a new protocol. Require a meaningful distinction to survive the mapping. Check whether taking an action before translation agrees with taking the corresponding action after translation.

[`allProtocols`](../lean/ClaimTransport.lean#L109) proves that exact agreement of mapped states after every single step, together with agreement of observations, implies agreement of observations after every finite action sequence. [`intervention`](../lean/ClaimTransport.lean#L40) characterises when hidden differences can affect the next observation. Constant maps can still pass an agreement test, which is why the retained distinction and an explicit failure case matter.

The proof covers deterministic models. A physical claim also needs independent evidence that each model represents its system and that the mapped actions can actually be performed. In a stochastic setting the comparison would need to specify which distributions or decision losses must agree. No experiment on living subjects follows from the arithmetic example.
