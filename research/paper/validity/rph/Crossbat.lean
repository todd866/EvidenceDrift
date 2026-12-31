namespace Crossbat

-- In each arm, same individuals at both waves plus those seen at one or neither.
def feasible (early late both : Nat) : Prop :=
  ∃ x y z : Nat, x + both = early ∧ y + both = late ∧ x + y + z + both = 80

theorem overlap (s c : Nat) (h : feasible 72 40 s) (g : feasible 69 37 c) :
    58 ≤ s+c ∧ s+c ≤ 77 ∧ 416 ≤ 493-(s+c) ∧ 493-(s+c) ≤ 435 := by
  unfold feasible at *
  omega

theorem attained : feasible 72 40 32 ∧ feasible 69 37 26 ∧
    feasible 72 40 40 ∧ feasible 69 37 37 := by
  exact ⟨⟨40,8,0,by decide⟩,⟨43,11,0,by decide⟩,
         ⟨32,0,8,by decide⟩,⟨32,0,11,by decide⟩⟩

end Crossbat
