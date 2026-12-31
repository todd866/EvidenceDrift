import Std
namespace Maras

-- Ages in calendar years before 1950. Bounds are conditional on the
-- printed outer ranges. Allow the same extra slack on either side.
theorem spread (old young middle slack : Nat)
    (h : 43080 ≤ old + slack)
    (y : young ≤ 40360 + slack)
    (m : middle ≤ 41950 + slack) :
    young + 2720 ≤ old + 2*slack ∧ middle + 1130 ≤ old + 2*slack := by
  omega

theorem common (age slack : Nat)
    (h : 43080 ≤ age + slack) (y : age ≤ 40360 + slack) :
    1360 ≤ slack := by omega

-- Rounding to nearest ten in Table 2 implies a difference of at least
-- 450 and a sum of variances no greater than 285^2 + 265^2.
theorem rounding (num den : Nat) (n : 450^2 ≤ num)
    (d : den ≤ 285^2 + 265^2) :
    1239 * den < 1000 * num := by omega

end Maras
