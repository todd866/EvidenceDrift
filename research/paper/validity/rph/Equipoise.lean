namespace Equipoise

-- A clinician can prefer either arm or be personally undecided.
inductive View where | early | observe | undecided

def divided (v : Nat → View) : Prop :=
  (∃ i, v i = .early) ∧ (∃ i, v i = .observe)

theorem disagreement_without_uncertainty :
    ∃ v, divided v ∧ ∀ i, v i ≠ .undecided := by
  refine ⟨fun i => if i = 0 then .early else .observe, ⟨⟨0, rfl⟩, ⟨1, rfl⟩⟩, ?_⟩
  intro i
  by_cases h : i = 0 <;> simp [h]

-- Conditional on the 29 failures belonging to the population being forecast.
theorem threshold (n pass : Nat) (h : pass + 29 ≤ n)
    (target : 85 * n ≤ 100 * pass) : 194 ≤ n := by omega

theorem attained : 165 + 29 = 194 ∧ 85 * 194 ≤ 100 * 165 := by decide

-- The reported counts give no observation of who would clear all other gates.
theorem compatible_rescues (k : Nat) (h : k ≤ 29) :
    ∃ remaining, k + remaining = 29 ∧ k + remaining + 8 + 2 + 3 = 42 := by
  exact ⟨29 - k, by omega, by omega⟩

end Equipoise
