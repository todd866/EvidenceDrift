-- Peak count and largest component need not occur at the same instant.
-- At the original count peak six targets are active. Every component
-- contains at most three. At the projected component peak four targets
-- belong to one component and no more than five are active.
theorem outside_component (originalLargest projectedTotal : Nat)
    (bound : originalLargest ≤ 3) (lo : 4 ≤ projectedTotal)
    (hi : projectedTotal ≤ 5) :
    6 - originalLargest ≥ 3 ∧ projectedTotal - 4 ≤ 1 ∧
    6 - originalLargest ≥ (projectedTotal - 4) + 2 := by omega
