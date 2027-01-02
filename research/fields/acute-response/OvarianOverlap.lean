import Std

namespace OvarianOverlap

-- Every admissible candidate is either linked or unlinked.
theorem lower_bounds (eligible linked chosen heldOut pickedLinked pickedOther trainLinked : Nat)
    (h1 : pickedOther + linked ≤ eligible)
    (h2 : chosen = pickedLinked + pickedOther)
    (h3 : pickedLinked ≤ trainLinked + heldOut) :
    chosen + linked ≤ pickedLinked + eligible ∧
    chosen + linked ≤ trainLinked + heldOut + eligible := by
  omega

theorem broad (selected trained : Nat)
    (h : 110 ≤ selected + (121 - 109))
    (hsplit : selected ≤ trained + 93) :
    98 ≤ selected ∧ 5 ≤ trained := by omega

theorem narrow (selected trained : Nat)
    (h : 110 ≤ selected + (110 - 107))
    (hsplit : selected ≤ trained + 93) :
    107 ≤ selected ∧ 14 ≤ trained := by omega

end OvarianOverlap
#print axioms OvarianOverlap.broad
#print axioms OvarianOverlap.narrow
