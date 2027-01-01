-- Compare proportions by cross multiplication. A correction to marked
-- height cannot turn a non-win into a win at fixed positive widths.
theorem restoreHeight (w h otherW otherH extra : Nat)
    (before : w * otherH ≤ otherW * h) :
    w * otherH ≤ otherW * (h + extra) := by
  exact Nat.le_trans before (Nat.mul_le_mul_left otherW (Nat.le_add_right h extra))

theorem crossesHalf : 4546 < 26 * 175 ∧ 26 * 175 < 4586 := by decide
