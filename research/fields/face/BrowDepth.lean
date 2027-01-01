-- Removing the same fitted contribution of air depth A from total G
-- and the corresponding contribution from bone B = G - A.
theorem equalResiduals (g a b gFit aFit bFit : Int)
    (raw : g = a + b) (fit : gFit = aFit + bFit) (included : aFit = a) :
    g - gFit = b - bFit := by omega

-- Correlation magnitudes in units of 1/2000. All three printed
-- adjustments have VA >= .6515, -BA >= .6575 and -VB <= .3925
-- allowing half a last digit. The numerator VB - VA*BA is positive.
theorem numeratorPositive (va negBA negVB : Nat)
    (h : 1303 ≤ va) (k : 1315 ≤ negBA) (j : negVB ≤ 785) :
    negVB * 2000 < va * negBA := by
  have t := Nat.mul_le_mul h k
  omega
