import Std
-- Marginal ranges allow endpoint separations of 20 to 56 millennia.
-- Even seven ordered observations would leave at least one more than 3 kyr gap
-- at minimum separation (and more than 6 kyr at the central values).
theorem span (a b : Nat) (ha : 68 ≤ a ∧ a ≤ 86) (hb : 30 ≤ b ∧ b ≤ 48) :
    20 ≤ a-b ∧ a-b ≤ 56 := by omega

theorem gaps (a b c d e f g k : Nat) (wide : g > a + 6*k) :
    b > a+k ∨ c > b+k ∨ d > c+k ∨ e > d+k ∨ f > e+k ∨ g > f+k := by omega
