import Std
namespace StrokePath
-- matched positives p and matched negatives n require the same binary
-- coding on both sides. Nothing here links individual records.
theorem overlapCap (p n : Nat)
    (left : p ≤ 485) (right : n ≤ 217) : p+n ≤ 702 := by omega

-- Even if membership is identical, changes in group totals force
-- some exposure assignments to change or require a reporting difference.
theorem switches (both enter leave : Nat)
    (composite : both + leave = 4166)
    (stroke : both + enter = 4186) : enter = leave + 20 := by omega

-- If the annual percentage 2.19 is a simple count/person-time rate
-- rounded to two decimals, the denominator must exceed 2551 years.
-- s is any positive scale factor, exposure is t/s person-years.
theorem timeBound (t s : Nat) (hs : 0 < s)
    (rateUpper : 5600000 * s ≤ 2195 * t) :
    2551 * s < t := by omega
#print axioms overlapCap
#print axioms switches
#print axioms timeBound
end StrokePath
