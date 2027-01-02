import Std

-- Rate and half-width in hundredths. A 1.96 Wald half-width h
-- satisfies (100*h)^2*k = (196*r)^2 before rounding.
theorem too_narrow (k : Nat) (cap : k ≤ 483) :
    (100*55)^2*k < (196*1635)^2 := by
  omega
