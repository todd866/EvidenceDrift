import Std
namespace Psych

-- Cells in order: both, A only, B only, neither. A is an observed
-- PHQ remission. B is an observed Beck non-remission. Complements
-- include missing observations. There is no independence premise.
def possible (n a b x : Nat) : Prop :=
  ∃ u v w : Nat, x + u = a ∧ x + v = b ∧ x + u + v + w = n

theorem sharp (n a b x : Nat) :
    possible n a b x ↔ a + b ≤ n + x ∧ x ≤ a ∧ x ≤ b := by
  constructor
  · rintro ⟨u, v, w, ha, hb, hn⟩
    omega
  · intro h
    exact ⟨a-x, b-x, n+x-(a+b), by omega, by omega, by omega⟩

theorem sixWeeks (s p : Nat) :
    (possible 324 169 (266-94) s ∧ possible 329 164 (285-91) p) ↔
    (17 ≤ s ∧ s ≤ 169 ∧ 29 ≤ p ∧ p ≤ 164) := by
  rw [sharp, sharp]
  omega

theorem minimum (s p : Nat) (hs : possible 324 169 172 s)
    (hp : possible 329 164 194 p) : 46 ≤ s+p := by
  rw [sharp] at hs hp
  omega

#print axioms sharp
#print axioms sixWeeks
#print axioms minimum
end Psych
