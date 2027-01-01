import Std
-- Predicted Fst in ten-millionths, distance in km, using rounded slopes.
-- Intercept cancels. A longer same-side route can outrank a short crossing.
theorem crossing (same across : Nat) :
    49 * same > 49 * across + 153000 ↔ same ≥ across + 3123 := by omega

-- R² expressed in thousandths. Effect relative to previous residual.
example : 12 * (1000 - 690) < 100 * (729 - 690) ∧
    100 * (729 - 690) < 13 * (1000 - 690) := by decide
