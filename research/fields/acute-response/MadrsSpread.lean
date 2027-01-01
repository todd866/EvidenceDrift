import Std

namespace MadrsSpread

-- Each pair is one person's baseline and follow-up total.
def energy : List (Nat × Nat) → Nat
  | [] => 0
  | (a,b)::xs => (a-b + (b-a))^2 + energy xs

theorem bounded (xs : List (Nat × Nat))
    (h : ∀ p ∈ xs, p.1 ≤ 60 ∧ p.2 ≤ 60) :
    energy xs ≤ xs.length * 3600 := by
  induction xs with
  | nil => simp [energy]
  | cons p xs ih =>
    obtain ⟨a,b⟩ := p
    have hab := h (a,b) (by simp)
    have tail := ih (fun p hp => h p (by simp [hp]))
    have diff : a-b + (b-a) ≤ 60 := by simp at hab; omega
    have sq := Nat.pow_le_pow_left diff 2
    simp only [energy, List.length_cons]
    omega

-- Centring subtracts a nonnegative term from the raw sum of squares.
-- Even the uncentred sum cannot support sample SD >= 187/2.
theorem excludesRounded94 (xs : List (Nat × Nat))
    (h : ∀ p ∈ xs, p.1 ≤ 60 ∧ p.2 ≤ 60) (n : xs.length = 136) :
    4 * energy xs < (xs.length - 1) * 187^2 := by
  have bound := bounded xs h
  omega

#print axioms excludesRounded94
end MadrsSpread
