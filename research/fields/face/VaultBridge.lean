-- 9 of 10 directly tested candidates have complete regional scans.
-- Of those 9, four peak in 5 or 11 and three also pass both heel tests.
-- The tenth misses the alternate heel threshold, whatever its regional peak.
theorem one_missing (peak both : Nat)
    (h : peak ≤ 1) (heel : both ≤ 0) :
    4 ≤ 4 + peak ∧ 4 + peak ≤ 5 ∧ 3 + both = 3 := by
  omega

-- At least nine of the 15 evaluable orbital panels must also be among
-- the 20 high-correlation panels for the upper-face marker.
theorem shared_panels (common : Nat) (h : 15 + 20 ≤ 26 + common) :
    9 ≤ common := by
  omega
