namespace Ostuni
-- Endpoints constrain placement inside the printed ranges only.
theorem separated (a b : Int)
    (h : (a ≤ 27810 ∧ 28640 ≤ b) ∨ (a ≤ 27810 ∧ 28787 ≤ b) ∨
         (a ≤ 28566 ∧ 29466 ≤ b)) : 830 ≤ b - a := by omega

theorem lowerLabel (x : Int) (h : 27432 ≤ x ∧ x ≤ 27809) :
    (∀ y : Int, 26499 ≤ y ∧ y ≤ 27171 → 261 ≤ x - y) ∧
    (∃ z : Int, 27729 ≤ z ∧ z ≤ 28289 ∧ 27432 ≤ z ∧ z ≤ 27809) := by
  constructor
  · intro y hy
    omega
  · exact ⟨27729, by decide⟩
end Ostuni
