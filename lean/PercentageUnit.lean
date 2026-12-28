namespace PercentageUnit

-- A positive number k of percentage units, possibly scaled to retain
-- decimals, gives fractions k/(100*s) and k/(N*s). Cancel the common
-- positive scale. Cross multiplication has only one equality case.
theorem invisible (k n : Nat) (hk : 0 < k) :
    k * 100 = k * n ↔ n = 100 := by
  constructor
  · intro h
    exact (Nat.eq_of_mul_eq_mul_left hk h).symm
  · intro h
    rw [h]

theorem attenuated (k n : Nat) (hk : 0 < k) (hn : 100 < n) :
    k * 100 < k * n := by
  exact Nat.mul_lt_mul_of_pos_left hn hk

-- Reporting 5.7 percent to one decimal, allowing both half-unit ties.
def displays57 (events total : Nat) : Prop :=
  113 * total ≤ 2000 * events ∧ 2000 * events ≤ 115 * total

theorem two_denominators (x y : Nat) :
    displays57 x 70 ∧ displays57 y 407 ↔ x = 4 ∧ y = 23 := by
  unfold displays57
  omega

end PercentageUnit
