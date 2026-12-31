-- x and y are intersections with the specific adverse-event code.
theorem uncodedLowerBound (x y : Nat) (hx : x ≤ 4) (hy : y ≤ 2) :
    156 ≤ (111-x) + (51-y) := by omega

theorem behaviourRows :
    178+180+215 = 573 ∧ 176+214 = 390 ∧ 176+176+214 = 566 ∧
    573+179 = 752 ∧ 2+2+1 = 5 := by decide

-- Keeping all 111 transitions but changing their timing leaves the maximum
-- unchanged. Either all or none could still be present at the final visit.
theorem timing (persistent : Nat) (h : persistent ≤ 111) :
    ∃ transient : Nat, persistent + transient = 111 := by
  exact ⟨111-persistent, by omega⟩
