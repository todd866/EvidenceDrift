import Std
-- Heterozygous count h in n sites. Removing at most 12 percent of sites
-- cannot lift a rate <= 7.5 per 10000 to 9 per 10000, even retaining all h.
theorem maskBound (n h kept left : Nat) (positive : n > 0)
    (rate : 100000 * h ≤ 75 * n) (coverage : 100 * kept ≥ 88 * n)
    (subset : left ≤ h) : 10000 * left < 9 * kept := by omega
