namespace Obstetric

-- Exactly which disagreement counts are compatible with two margins?
-- a and b are positive counts, n is the population, d is discordance.
def feasible (n a b d : Nat) : Prop :=
  ∃ both onlyA onlyB neither : Nat,
    both + onlyA + onlyB + neither = n ∧ both + onlyA = a ∧
    both + onlyB = b ∧ onlyA + onlyB = d

theorem sharp (n a b d : Nat) :
    feasible n a b d ↔ a ≤ b+d ∧ b ≤ a+d ∧ d ≤ a+b ∧
      a+b+d ≤ 2*n ∧ (a+b+d)%2 = 0 := by
  constructor
  · rintro ⟨x,y,z,w,h₁,h₂,h₃,h₄⟩
    omega
  · intro h
    exact ⟨(a+b-d)/2, (a+d-b)/2, (b+d-a)/2, n-(a+b+d)/2, by omega⟩

-- Same marginals permit radically different patient overlap.
theorem small :
    feasible 412 16 27 11 ∧ feasible 412 16 27 25 ∧
    feasible 412 16 27 43 := by
  simp only [sharp]
  decide

theorem large (d : Nat) (h : feasible 412 65 32 d) : 33 ≤ d ∧ d ≤ 97 := by
  rw [sharp] at h
  omega

end Obstetric
