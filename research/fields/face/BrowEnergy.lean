namespace BrowEnergy

-- Shares and decreases in compliance expressed in common rational units.
-- Assume the spectral bounds for a one-fifth increase in modulus.
theorem ordered (sa sb da db : Nat)
    (lower : sa ≤ 6*da) (upper : 5*db ≤ sb)
    (gap : 6*sb < 5*sa) : db < da := by
  omega

-- Swapping a selected cell for one with larger summed sensitivity improves
-- the first-order objective, keeping the count constant.
theorem swap (rest old new : Nat) (better : old < new) :
    rest + old < rest + new := by omega

end BrowEnergy
