import Std

-- Rates in tenths. Implied national endpoints are 75/26 and 156/5.
-- Compare changes by cross multiplication, then compare fold changes.
theorem gradient_reversal :
    (156 - 75 : Nat) * 26 * 5 > 156 * 26 - 75 * 5 ∧
    (156 : Nat) * 75 * 5 < 156 * 26 * 75 := by decide

-- Hundredths. Even an upper bound on the national absolute increase
-- (its upper final rate) falls below the lower NT increase.
-- The minimum national fold exceeds the maximum NT fold.
theorem rounding_envelope :
    (1555 - 755 : Nat) * 45 > 1565 * 10 ∧
    (1555 : Nat) * 255 * 745 > 1565 * 55 * 755 ∧
    (1505 : Nat) < 2 * 755 ∧ 151 * 1 > 2 * 75 := by decide
