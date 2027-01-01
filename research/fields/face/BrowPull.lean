-- The direction of a raw change need not survive scaling by force.
-- Compare ratios by cross multiplication in fixed-point units.
theorem perForceBound (base added err force total : Nat)
    (lo hi : Nat) (hlo : lo + err ≤ base) (hhi : added + err ≤ hi)
    (separated : hi * force < lo * total) :
    (added + err) * force < (base - err) * total := by
  have h : lo ≤ base - err := by omega
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_right force hhi)
    (Nat.lt_of_lt_of_le separated (Nat.mul_le_mul_right total h))
