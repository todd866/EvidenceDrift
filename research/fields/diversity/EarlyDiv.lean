import Std

-- With only two final counts and unobserved lineage losses,
-- either site can be the source in a split then loss model.
def reachable (source endHere endAway : Nat) : Prop :=
  ∃ localLoss migrantLoss : Nat, localLoss + endHere = source ∧
    migrantLoss + endAway = source

theorem twoOrigins (a b s : Nat) (ha : a ≤ s) (hb : b ≤ s) :
    reachable s a b ∧ reachable s b a := by
  constructor
  · exact ⟨s - a, s - b, by omega, by omega⟩
  · exact ⟨s - b, s - a, by omega, by omega⟩
