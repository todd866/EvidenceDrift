namespace MandebRelay

-- A crew may serve again once duty and recovery fit between its pickups.
theorem roster (busy recovery period crews : Nat) (positive : 0 < crews)
    (fits : busy + recovery ≤ crews * period)
    (tight : (crews - 1) * period < busy + recovery) :
    ∀ n : Nat, busy + recovery ≤ n * period ↔ crews ≤ n := by
  intro n
  constructor
  · intro hn
    apply Nat.le_of_not_gt
    intro h
    have le : n ≤ crews - 1 := by omega
    have := Nat.mul_le_mul_right period le
    omega
  · intro hn
    exact Nat.le_trans fits (Nat.mul_le_mul_right _ hn)

end MandebRelay
