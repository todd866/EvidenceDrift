namespace Goyet
-- A common weighted allele contrast against K and G at one site.
theorem cancel (w k g x : Int) :
    w*(k-x) - w*(g-x) = w*(k-g) := by
  rw [← Int.mul_sub]
  congr 1
  omega

-- Printed values in millionths. Allow a full unit per displayed value.
theorem paglicci (a b direct : Int)
    (ha : -1370 ≤ a ∧ a ≤ -1368)
    (hb : 3010 ≤ b ∧ b ≤ 3012)
    (hc : 3394 ≤ direct ∧ direct ≤ 3396) :
    a - b < 0 ∧ 7772 ≤ direct - (a - b) := by omega
end Goyet
