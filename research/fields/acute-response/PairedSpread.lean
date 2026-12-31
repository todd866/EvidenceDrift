namespace PairedSpread

-- The triangle inequality requires t² * (SDpre - SDpost)² ≤ n * change².
-- Integers in thousandths, with rounding in the most favourable direction.
theorem impossible (t gap change n : Nat)
    (bounds : (2615 ≤ t ∧ 9790 ≤ gap ∧ change ≤ 4640 ∧ n = 16) ∨
              (3915 ≤ t ∧ 13480 ≤ gap ∧ change ≤ 10890 ∧ n = 17) ∨
              (4535 ≤ t ∧ 12130 ≤ gap ∧ change ≤ 10360 ∧ n = 17)) :
    n * (change * change) < (t * gap) * (t * gap) / 1000000 := by
  rcases bounds with h | h | h <;>
    obtain ⟨a,b,c,rfl⟩ := h <;>
    apply Nat.lt_of_le_of_lt (Nat.mul_le_mul (Nat.le_refl _) (Nat.mul_le_mul c c)) <;>
      apply Nat.lt_of_lt_of_le _
        (Nat.div_le_div_right (Nat.mul_le_mul (Nat.mul_le_mul a b) (Nat.mul_le_mul a b))) <;> decide
end PairedSpread

-- Outward rounded lower SD bounds in thousandths, using squared t.
-- The largest possible corrected g is below 692/1000.
theorem sdBounds :
    17 * (10890 * 1000)^2 < (3915 * (14085 - 2616))^2 ∧
    17 * (10360 * 1000)^2 < (4535 * (14835 - 5415))^2 ∧
    2 * (3010 * 124 * 1000)^2 < (2616^2 + 5415^2) * (127 * 692)^2 := by decide
