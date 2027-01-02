import Std

-- Uniform errors are in hundredths of a z unit with common denominator n.
-- If the weight loading is at most 56/55 (or 62/49), use the first
-- pair of observations. If it is at least that large, use the second.
theorem raw_bound (n e h₁ w₁ h₂ w₂ : Nat)
    (a : h₁ ≤ 29*n + e) (b : 49*n ≤ w₁ + e)
    (c : 81*n ≤ h₂ + e) (d : w₂ ≤ 63*n + e)
    (k : 55*w₁ ≤ 56*h₁ ∨ 56*h₂ ≤ 55*w₂) :
    357*n ≤ 37*e := by omega

theorem change_bound (n e h₁ w₁ h₂ w₂ : Nat)
    (a : h₁ ≤ 23*n + e) (b : 55*n ≤ w₁ + e)
    (c : 75*n ≤ h₂ + e) (d : w₂ ≤ 69*n + e)
    (k : 49*w₁ ≤ 62*h₁ ∨ 62*h₂ ≤ 49*w₂) :
    423*n ≤ 37*e := by omega

-- A single nonnegative rational loading k / m implies the disjunction
-- used above, after multiplying through by the positive denominator.
theorem common_loading (a b k m h₁ h₂ w₁ w₂ : Nat) (hm : 0 < m)
    (first : m*w₁ = k*h₁) (second : m*w₂ = k*h₂) :
    b*w₁ ≤ a*h₁ ∨ a*h₂ ≤ b*w₂ := by
  rcases Nat.le_total (b*k) (a*m) with hl | hr
  · left
    apply Nat.le_of_mul_le_mul_left _ hm
    rw [Nat.mul_left_comm m b, first, ← Nat.mul_assoc, Nat.mul_left_comm m a, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right h₁ hl
  · right
    apply Nat.le_of_mul_le_mul_left _ hm
    rw [Nat.mul_left_comm m b, second, ← Nat.mul_assoc b, Nat.mul_left_comm m a, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right h₂ hr
