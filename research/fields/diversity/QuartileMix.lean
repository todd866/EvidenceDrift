import Std

-- Fixed-point units for an abstract chain-rule decomposition:
-- total = share * observed information + nonnegative extra terms.
theorem lower_bound (k m known missing between total : Nat)
    (h : (k + m) * total = k * known + m * missing + (k+m) * between) :
    k * known ≤ (k + m) * total := by
  rw [h]
  omega

-- No nonnegative or signed real weighting can supply positive weight
-- from zero records. Integer counts and scaled integer weights suffice here.
theorem absent (weight : Nat) : 0 * weight ≠ 1 := by simp

-- Weights scaled so total mass is four units. One record has one unit.
-- Effective sample size = 16 / (1 + sum of other squared weights).
theorem concentration (s scale : Nat) :
    (4*scale)^2 ≤ 16 * (scale^2 + s) := by
  rw [Nat.mul_pow, Nat.mul_add]
  omega

-- For the upper quartiles the largest positive category difference is
-- Black in Salvador and White (reverse direction) in Bambui.
theorem variation_order :
    (420*112-12*763 : Nat)*(626*121) >
    (311*121-7*626)*(763*112) := by decide
