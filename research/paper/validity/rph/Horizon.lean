namespace Horizon

-- s is the number succeeding after cancellation, conditional on 244
-- successes without cancellation. Both starting arms have 476 assignments.
theorem crossover (s : Nat) :
    (244+s)*476 > 162*952 ↔ s > 80 := by omega

-- Without a link to subsequent outcomes, both orderings are feasible.
theorem unidentified :
    ∃ x y : Nat, x ≤ 198 ∧ y ≤ 198 ∧
    (244+x)*476 < 162*952 ∧ (244+y)*476 > 162*952 := by
  exact ⟨0,89,by decide⟩

-- If the two counts describe nested endpoints, the gap is determined.
theorem nested (s : Nat) (h : 244+s = 174+159) :
    s = 89 ∧ s ≤ 99+99 ∧ (244+s)*476 > 162*952 := by omega

end Horizon
