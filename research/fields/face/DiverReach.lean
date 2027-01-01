-- Per-copy increments in thousandths. Sum over ten equally likely roles.
def weight (copies increment : Nat) := 1000 + copies * increment

theorem equalExpected (copies : Nat) :
    9 * weight copies 0 + weight copies 50 = 10 * weight copies 5 := by
  unfold weight
  omega

-- Equality survives aggregation over any genotype counts.
theorem equalPools (absent one two : Nat) :
    (9 * weight 0 0 + weight 0 50) * absent +
    (9 * weight 1 0 + weight 1 50) * one +
    (9 * weight 2 0 + weight 2 50) * two =
    10 * weight 0 5 * absent + 10 * weight 1 5 * one + 10 * weight 2 5 * two := by
  simp only [equalExpected]
