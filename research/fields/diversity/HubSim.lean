namespace HubSim
-- Percent times percent in units of one ten-thousandth.
theorem recipes :
    80 * 90 = 7200 ∧ 80 * 10 = 800 ∧ 90 * 80 = 7200 ∧
    90 * 20 = 1800 ∧ 7200 < 7500 := by decide

-- Branch shares in thousandths, probability difference in thousandths.
-- Requires independent branch draws and no effect off the joint branch.
theorem diluted (a b d : Nat) (ha : a ≤ 38) (hb : b ≤ 38) (hd : d ≤ 560) :
    a * b * d < 1000000 := by
  have h := Nat.mul_le_mul (Nat.mul_le_mul ha hb) hd
  omega
end HubSim
