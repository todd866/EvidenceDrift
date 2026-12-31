import Std

namespace CoercionOdds

-- Probabilities p/d (informal), q/d (detained), same positive denominator.
theorem ceiling (p q d : Nat) (h : q ≤ d) (baseline : d ≤ 5*p) :
    q ≤ 5*p := by omega

-- At OR 43/5 the prevalence ratio equals 43d / (5d + 38p).
-- Compare with 8 after clearing the positive denominator.
theorem threshold (p d : Nat) :
    8*(5*d+38*p) < 43*d ↔ 304*p < 3*d := by omega

theorem pooledRounding (p q : Nat) (hp : 245 ≤ p) (hq : q ≤ 745) :
    100*q < 305*p := by omega

end CoercionOdds
