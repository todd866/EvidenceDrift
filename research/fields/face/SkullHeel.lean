namespace SkullHeel

-- Reversing the counted allele at both sites preserves their sign product.
theorem flip (s h : Int) : (-s) * (-h) = s * h := by
  exact Int.neg_mul_neg s h

-- Nonnegative weighted sums (at least one weight positive) have positive
-- skull and negative heel signs for these two reported
-- marginal associations, scaled to thousandths. No causal inference.
theorem directions (a b : Nat) (positive : 0 < a + b) :
    0 < 89 * (a : Int) + 109 * (b : Int) ∧
    (-36 : Int) * a + (-38 : Int) * b < 0 := by
  omega

end SkullHeel
