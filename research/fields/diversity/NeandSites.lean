import Std

-- Arbitrary deletion of eastern and western labels. At worst, every
-- comparison removed had agreed on the reversal.
theorem remainingMajority (east west removed agree : Nat)
    (budget : east + west ≤ 20)
    (bound : removed ≤ 36 * east + 37 * west)
    (kept : 1042 ≤ agree + removed) :
    1332 < 2 * agree + removed := by omega

-- Correlations in units of 1/100000, with rounding slack.
theorem siteSeparation (same other : Nat)
    (low : 13350 ≤ same) (high : other ≤ 6728) :
    19 * other < 10 * same := by omega
