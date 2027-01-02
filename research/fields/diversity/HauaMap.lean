import Std

theorem coverage (both firstOnly lastOnly neither : Nat)
    (b : both = 54) (f : both + firstOnly = 63)
    (l : both + lastOnly = 150)
    (n : both + firstOnly + lastOnly + neither = 160) :
    firstOnly = 9 ∧ lastOnly = 96 ∧ neither = 1 := by omega

-- One unknown target end per line, with no restriction on orientation.
theorem possible (k : Nat) :
    (∃ i j : Nat, i ≤ 9 ∧ j ≤ 96 ∧ k = 54 + i + j) ↔
    54 ≤ k ∧ k ≤ 159 := by
  constructor
  · rintro ⟨i,j,h1,h2,h3⟩
    omega
  · intro h
    exact ⟨min 9 (k-54), k-54-min 9 (k-54), by omega, by omega, by omega⟩
