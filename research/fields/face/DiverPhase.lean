-- Count the discordant chromosomes even if every lead copy is paired.
theorem unavoidable (lead proxy both : Nat)
    (subset : both ≤ lead) : proxy - lead ≤ proxy - both := by omega

-- With fixed margins and positive association, complete nesting maximises
-- the covariance numerator. Its square is monotone on the same interval.
theorem upperPositive (n lead proxy both : Nat)
    (subset : both ≤ lead) :
    (n * both - lead * proxy)^2 ≤ (n * lead - lead * proxy)^2 := by
  have h := Nat.mul_le_mul_left n subset
  have bound : n * both - lead * proxy ≤ n * lead - lead * proxy := by omega
  exact Nat.pow_le_pow_left bound 2
