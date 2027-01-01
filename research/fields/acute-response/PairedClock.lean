import Std

namespace PairedClock

-- 143 Poor and 55 Good. Cross-multiply the difference of two
-- risk differences by 143 * 55. Completion counts may vary independently.
def excess (poorEvent goodEvent poorDeath goodDeath : Int) : Int :=
  55 * (poorEvent - poorDeath) - 143 * (goodEvent - goodDeath)

theorem envelope (ep eg dp dg : Int)
    (a : 35 ≤ ep ∧ ep ≤ 41) (b : 1 ≤ eg ∧ eg ≤ 3)
    (c : 23 ≤ dp ∧ dp ≤ 29) (d : 1 ≤ dg ∧ dg ≤ 3) :
    44 ≤ excess ep eg dp dg ∧ excess ep eg dp dg ≤ 1276 := by
  unfold excess
  omega

theorem attained :
    excess 35 3 29 1 = 44 ∧ excess 41 1 23 3 = 1276 := by decide

-- Under the extra assumption that death entails a composite event,
-- the six and two doubly censored cases each add either zero or one.
theorem nested (u v : Int) (hu : 0 ≤ u ∧ u ≤ 6) (hv : 0 ≤ v ∧ v ≤ 2) :
    374 ≤ 55 * (12 + u) - 143 * v ∧ 55 * (12 + u) - 143 * v ≤ 990 := by
  omega

-- q is an integer threshold in basis points. Crossing includes equality.
theorem disagreement (ep dp q : Int)
    (eventFloor : 35 ≤ ep) (deathCeiling : dp ≤ 29)
    (lo : 29 * 10000 < 143 * q) (hi : 143 * q ≤ 35 * 10000) :
    dp * 10000 < 143 * q ∧ 143 * q ≤ ep * 10000 := by
  omega

-- At ten years both signs are possible even with nesting.
-- Poor has 4 definite event-only cases and Good has 0.
-- Four additional event-only cases among the 10 doubly censored Good
-- records suffice for a negative contrast. All other unknown pairs
-- can have matching outcomes, including a death for the Good case
-- with known composite event and censored mortality follow-up.
theorem later :
    55 * (4 : Int) - 143 * 4 < 0 ∧
    0 < 55 * (4 : Int) - 143 * 0 := by decide

end PairedClock
