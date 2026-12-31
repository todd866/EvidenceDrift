namespace ReachSelection

-- At fixed capacity, a gain in recorded cases replaces other selections.
theorem replacement (both oldOnly newOnly oldHits newHits oldOther newOther : Nat)
    (quota : both + oldOnly = both + newOnly)
    (old : oldHits + oldOther = oldOnly)
    (new : newHits + newOther = newOnly)
    (gain : newHits = oldHits + 5) :
    newOnly = oldOnly ∧ 5 ≤ oldOnly ∧ oldOther = newOther + 5 := by omega

-- Two equally likely training worlds with counts exchanged. Training on
-- either gives a strict gain over fixed selection if the counts differ.
theorem train (x y : Nat) (h : x ≠ y) :
    x + y < max x y + max y x := by omega

-- In an independent exchangeable test pair, the training choice cannot
-- improve the sum over the two equally weighted test orderings.
theorem test (chooseFirst : Bool) (x y : Nat) :
    (if chooseFirst then x else y) + (if chooseFirst then y else x) = x + y := by
  cases chooseFirst <;> simp [Nat.add_comm]
end ReachSelection
