namespace SustainedFrame

-- Partition the endpoint under a nesting assumption.
theorem endpoint_gap (sA sB delayedA delayedB nA nB : Nat)
    (higher : (sB + delayedB) * nA < (sA + delayedA) * nB)
    (durableLower : sA * nB ≤ sB * nA) :
    delayedB * nA < delayedA * nB := by
  simp only [Nat.add_mul] at higher
  omega

-- Same endpoint totals of 60/100 vs 50/100 in two possible histories.
theorem opposite :
    55 + 5 = 60 ∧ 40 + 10 = 50 ∧ 55 > 40 ∧
    30 + 30 = 60 ∧ 45 + 5 = 50 ∧ 30 < 45 := by decide

end SustainedFrame
