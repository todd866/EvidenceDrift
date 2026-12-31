namespace Delirium

-- Units of 0.001 percentage point. All identified assessments are held fixed.
theorem robust (a b x y : Nat) (bound : b+y+500 < a) :
    b+y+250 < a+x-250 := by omega

-- In the continuous relaxation we can specify finely spaced target rates.
-- For any assigned rank from 0 to 53 this witness fits even after erosion.
def target (rank : Nat) := 37001 + 2*rank

theorem fits (lo hi rank : Nat) (l : lo ≤ 36750) (h : 37384 ≤ hi)
    (r : rank < 54) :
    ∃ extra : Nat, lo + extra = target rank ∧ 250 < extra ∧
      lo + extra + 250 < hi := by
  refine ⟨target rank - lo, ?_⟩
  unfold target
  omega

theorem preservesOrder (a b : Nat) : target a < target b ↔ a < b := by
  unfold target
  omega

-- With no assumptions about the unresolved group in either year.
theorem perth (older newer : Nat) (prev : older ≤ 2024) :
    31711 + older + 500 < 35774 + newer := by omega

-- Compare recorded shares and then compare with assessed denominators.
theorem denominatorFlip :
    35774 > 25378 ∧ 35774 * (35286+25378) < 25378 * (62909+35774) := by decide

end Delirium
