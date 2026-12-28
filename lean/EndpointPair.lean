/- Two definitions measured in the same two arms. Compare event proportions
by cross multiplication. The arithmetic cannot identify the definition
that a source used or establish a treatment effect. -/
namespace EndpointPair

def higher (a n b m : Nat) : Prop :=
  0 < n ∧ 0 < m ∧ b * n < a * m

theorem atMostOneReversal (a₁ a₂ b₁ b₂ n m : Nat)
    (first : higher a₁ n b₁ m) (second : higher a₂ n b₂ m) :
    ¬ (higher b₂ m a₁ n ∧ higher b₁ m a₂ n) := by
  unfold higher at *
  omega

theorem crossedCounts :
    higher 11 147 7 151 ∧ higher 19 147 12 151 ∧
    higher 12 151 11 147 ∧ higher 19 147 7 151 := by
  unfold higher
  decide

/- Scale both Mantel-Haenszel risk ratio sums by L, the LCM of trial
totals. X and Y are the other rows' scaled sums. For arm sizes n and m,
u = m * (L / (n + m)) and v = n * (L / (n + m)). With fixed sizes,
zero active events and B control events give a lower bound. -/
theorem mhLowerBound (X Y a b B u v : Nat) (hy : 0 < Y) (hb : b ≤ B) :
    0 < Y + v * b ∧ 0 < Y + v * B ∧
    X * (Y + v * b) ≤ (X + u * a) * (Y + v * B) := by
  refine ⟨Nat.lt_of_lt_of_le hy (Nat.le_add_right _ _),
          Nat.lt_of_lt_of_le hy (Nat.le_add_right _ _), ?_⟩
  exact Nat.mul_le_mul (Nat.le_add_right _ _)
    (Nat.add_le_add_left (Nat.mul_le_mul_left v hb) Y)

end EndpointPair
