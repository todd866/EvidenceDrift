namespace VaultLookup

-- For a fixed probability expressed as numerator / denominator,
-- the larger family threshold implies the smaller family threshold.
theorem nested (n d : Nat) (h : 20 * (2527 * 15) * n < d) :
    20 * 60 * n < d := by omega

-- A common numerator scale of 10^9 for the two rounded whole-vault
-- probabilities. Both clear the small-family threshold only.
example : ∀ n : Nat, 13058 ≤ n → n ≤ 36924 →
    20 * 60 * n < 1000000000 ∧ 1000000000 ≤ 20 * (2527 * 15) * n := by
  intro n h h'
  omega

end VaultLookup
