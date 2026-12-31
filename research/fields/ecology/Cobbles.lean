import Std
namespace Cobbles

-- For the later minus glacial difference, weight the largest batch
-- by a and the remaining pooled records by b. Denominators cleared.
theorem threshold (a b : Nat) :
    (7 * 657 - 85 * 20) * (43 * 46) * a >
      (17 * 46 - 15 * 43) * (20 * 657) * b ↔
    3767201 * a > 900090 * (a + b) := by omega

-- Earlier exceeds glacial under every common two-group weighting.
theorem earlier (a b : Nat) (nonzero : 0 < a + b) :
    (10 * 657 - 85 * 17) * (39 * 43) * a +
    (24 * 43 - 17 * 39) * (17 * 657) * b > 0 := by omega

theorem denominators :
    22 * 700 > 102 * 66 ∧ 22 * 5421 < 102 * 1483 := by decide
end Cobbles
