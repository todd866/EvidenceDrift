namespace VilTrace

-- Existential counterexample. Within-age treatment comparisons can both
-- favour treatment while younger people have higher observed risk in each arm.
def below (x n y m : Nat) : Prop := x * m < y * n

theorem mdd_crossed_contrasts :
    below 33 122 31 80 ∧ below 177 934 159 685 ∧
    below 159 685 31 80 ∧ below 177 934 33 122 := by
  unfold below
  decide

-- Drug-placebo ordering alone cannot determine the age ordering.
theorem age_not_identified :
    ¬ (∀ a b c d : Nat, a < b → c < d → c ≤ a) := by
  intro h
  exact (by decide : ¬ (3 ≤ 1)) (h 1 2 3 4 (by decide) (by decide))

end VilTrace
