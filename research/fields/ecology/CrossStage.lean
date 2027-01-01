namespace CrossStage

-- z, a and b count levels 0, 1 and 2. D is the sum of deficits
-- below 3 and B sums the number of pairs of missing steps.
theorem belowThree (z a b D B : Int)
    (first : D = 3*z + 2*a + b) (second : B = 3*z + a) :
    z + a + b = D - B + z := by omega

-- For every admissible coastal early history, at least 99 percent
-- of the saved run-rounds accrue at level 3.
theorem coast (earlyFull earlyKin : Nat)
    (hf : earlyFull ≤ 11512) (hk : 8197 ≤ earlyKin) (upper : earlyKin ≤ 8519) :
    99 * (698734 - 99001) < 100 * ((698734 - earlyFull) - (99001 - earlyKin)) := by
  omega
end CrossStage
